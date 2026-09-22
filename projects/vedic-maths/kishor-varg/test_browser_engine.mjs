import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";


const html = fs.readFileSync(new URL("./index.html", import.meta.url), "utf8");
const scripts = html.split("<script>").slice(1).map(part => part.split("</script>")[0]);
assert.equal(scripts.length, 1, "Expected one inline application script");

function stubElement() {
  return {
    value:"mixed",
    disabled:true,
    textContent:"",
    placeholder:"",
    className:"",
    style:{ setProperty(){}, width:"" },
    classList:{ add(){}, remove(){}, toggle(){} },
    addEventListener(){},
    setAttribute(){},
    setSelectionRange(){},
    focus(){},
    scrollIntoView(){},
  };
}

const elements = new Map();
const getElement = id => {
  if (!elements.has(id)) elements.set(id,stubElement());
  return elements.get(id);
};
getElement("questionType").value = "mixed";
getElement("timeMode").value = "auto";

const windowObject = {
  matchMedia:() => ({matches:false}),
};
const sandbox = {
  window:windowObject,
  document:{
    getElementById:getElement,
    querySelector:stubElement,
  },
  console,
  fetch:async () => { throw new Error("not used by generator audit"); },
  performance:{now:() => 0},
  requestAnimationFrame:() => 0,
  cancelAnimationFrame(){},
  setTimeout,
  clearTimeout,
  Math,
  Number,
  String,
  Object,
};
windowObject.window = windowObject;
vm.runInNewContext(scripts[0],sandbox,{filename:"kishor-varg/index.html"});

const engine = windowObject.KishorQuestionEngine;
assert.ok(engine,"Browser question engine should be exposed");
const allowedDivisors = new Set([19,29,39,49,59,69,79,89,99]);

for (const type of engine.types) {
  for (let i=0; i<500; i+=1) {
    const q = engine.generate(type);
    const nums = (q.prompt.match(/\d+/g) || []).map(Number);

    if (type === "square3") {
      assert.equal(nums.length,1);
      assert.ok(nums[0] >= 100 && nums[0] <= 999);
      assert.equal(Number(q.answer),nums[0]**2);
    }
    if (type === "sum_squares") {
      assert.equal(nums.length,2);
      assert.ok(nums.every(n => n >= 10 && n <= 99));
      assert.equal(Number(q.answer),nums[0]**2 + nums[1]**2);
    }
    if (type === "nikhilam3") {
      assert.equal(nums.length,3);
      assert.ok(nums.every(n => n >= 1001 && n <= 1010));
      assert.equal(Number(q.answer),nums.reduce((a,b) => a*b,1));
    }
    if (type === "triple2") {
      assert.equal(nums.length,3);
      assert.ok(nums.every(n => n >= 10 && n <= 55));
      assert.ok(nums.every(n => String(n).split("").every(digit => Number(digit) <= 5)));
      assert.equal(Number(q.answer),nums.reduce((a,b) => a*b,1));
    }
    if (type === "algebra") {
      const terms = [...q.prompt.matchAll(/\((\d*)x ([+-]) (\d+)\)/g)]
        .map(match => [Number(match[1] || 1),Number(match[3]) * (match[2] === "-" ? -1 : 1)]);
      assert.equal(terms.length,4);
      assert.ok(terms.every(([a,b]) => a >= 1 && a <= 5 && Math.abs(b) >= 1 && Math.abs(b) <= 5));
      const [[a,b],[c,d],[e,f],[g,h]] = terms;
      assert.equal(q.answer,[a*c+e*g,a*d+b*c+e*h+f*g,b*d+f*h].join(","));
    }
    if (type === "divisibility") {
      assert.equal(nums.length,2);
      assert.ok(nums[0] >= 100000 && nums[0] <= 999999);
      assert.ok(allowedDivisors.has(nums[1]));
      assert.equal(q.answer,`${Math.floor(nums[0]/nums[1])},${nums[0]%nums[1]}`);
    }
    if (type === "multiply4") {
      assert.equal(nums.length,2);
      assert.ok(nums.every(n => n >= 1000 && n <= 9999));
      assert.equal(Number(q.answer),nums[0]*nums[1]);
    }
    if (type === "sqrt6") {
      assert.equal(nums.length,1);
      assert.ok(nums[0] >= 100000 && nums[0] <= 999999);
      assert.equal(Number.isInteger(Math.sqrt(nums[0])),false);
      assert.equal(q.answer,Math.sqrt(nums[0]).toFixed(2));
    }
    if (type === "division") {
      assert.equal(nums.length,2);
      assert.ok(nums[0] >= 100000 && nums[0] <= 999999);
      assert.ok(nums[1] >= 10 && nums[1] <= 99);
      assert.ok(nums[1] % 10 > 5);
      assert.equal(q.answer,(nums[0]/nums[1]).toFixed(2));
    }
  }
}

console.log(`Browser generator audit passed: ${engine.types.length * 500} random questions`);
