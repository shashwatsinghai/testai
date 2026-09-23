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
    hidden:false,
    open:false,
    children:[],
    listeners:{},
    style:{ setProperty(){}, width:"" },
    classList:{ add(){}, remove(){}, toggle(){} },
    addEventListener(type,handler){ this.listeners[type] = handler; },
    dispatch(type,event={}){ return this.listeners[type]?.(event); },
    replaceChildren(){ this.children = []; },
    append(child){ this.children.push(child); },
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
let now = 0;
let fetchQuestion = async () => { throw new Error("static hosting"); };
const sandbox = {
  window:windowObject,
  document:{
    getElementById:getElement,
    querySelector:stubElement,
    createElement:stubElement,
  },
  console,
  fetch:(...args) => fetchQuestion(...args),
  performance:{now:() => now},
  requestAnimationFrame:() => 0,
  cancelAnimationFrame(){},
  setTimeout,
  clearTimeout,
  AbortController,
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
      const answer = q.answer.match(/^(-?\d+)x\^2 ([+-]) (\d+)x ([+-]) (\d+)$/);
      assert.ok(answer);
      assert.deepEqual([Number(answer[1]),Number(answer[3])*(answer[2] === "-" ? -1 : 1),Number(answer[5])*(answer[4] === "-" ? -1 : 1)],[a*c+e*g,a*d+b*c+e*h+f*g,b*d+f*h]);
      assert.equal(q.answer_mode,"polynomial");
    }
    if (type === "divisibility") {
      assert.equal(nums.length,2);
      assert.ok(nums[0] >= 100000 && nums[0] <= 999999);
      assert.ok(allowedDivisors.has(nums[1]));
      let finalNumber = nums[0];
      const osculator = (nums[1]+1)/10;
      while (finalNumber >= 100) finalNumber = Math.floor(finalNumber/10) + osculator*(finalNumber%10);
      const decision = finalNumber%nums[1] === 0 ? "विभाज्य" : "अविभाज्य";
      assert.equal(q.answer,`${finalNumber},${decision}`);
      assert.equal(q.answer_mode,"verdict");
      assert.equal(nums[0]%nums[1] === 0,finalNumber%nums[1] === 0);
      assert.ok(q.display_answer.includes(`अंतिम संख्या ${finalNumber}`));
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
    const explanation = engine.explain(q);
    assert.ok(explanation.length >= 2, `${type} should have solution steps`);
    assert.ok(explanation.at(-1).includes(q.display_answer) || explanation.at(-1).includes(q.answer));
    assert.equal(engine.checkAnswer(q.answer,q),true,`${type} should accept its answer`);
  }
}

const algebra = engine.generate("algebra");
assert.equal(engine.checkAnswer(algebra.answer.replace("x^2","x²"),algebra),true,"superscript notation should work");
assert.equal(engine.checkAnswer(algebra.answer.replace("x^2","x^3"),algebra),false,"higher powers must fail");
assert.equal(engine.checkAnswer("10,4,-14",algebra),false,"coefficient list is not a polynomial answer");
const simplePolynomial = {...algebra,answer:"1x^2 + 1x - 3"};
assert.equal(engine.checkAnswer("x²+x-3",simplePolynomial),true,"implicit unit coefficients should work");
assert.equal(engine.checkAnswer("-3+x+x^2",simplePolynomial),true,"equivalent term order should work");
const devanagari = algebra.answer.replace(/\d/g,digit => String.fromCharCode(0x0966 + Number(digit)));
assert.equal(engine.checkAnswer(devanagari,algebra),true,"Hindi digits should be accepted");
assert.equal(engine.checkAnswer(algebra.answer.replace(/-/g,"−"),algebra),true,"mathematical minus sign should be accepted");
const verdict = engine.generate("divisibility");
const [finalText,decisionText] = verdict.answer.split(",");
assert.equal(engine.checkAnswer(`${finalText} ${decisionText} है`,verdict),true,"the verdict can be written in words");
assert.equal(engine.checkAnswer(`${finalText},${decisionText === "विभाज्य" ? "अविभाज्य" : "विभाज्य"}`,verdict),false,"wrong written verdict must fail");

const waitForUI = () => new Promise(resolve => setImmediate(resolve));
const main = getElement("mainBtn");
const reset = getElement("resetBtn");
const questionType = getElement("questionType");
const questionText = getElement("questionText");
const timeMode = getElement("timeMode");
const answerInput = getElement("answerInput");
const solutionPanel = getElement("solutionPanel");

let resolveFirst;
fetchQuestion = () => new Promise(resolve => { resolveFirst = resolve; });
main.dispatch("click");
reset.dispatch("click");
resolveFirst({ok:true,json:async () => engine.generate("square3")});
await waitForUI();
assert.equal(questionText.textContent,"Start दबाइए","reset must discard an in-flight question");

const pending = [];
fetchQuestion = () => new Promise(resolve => pending.push(resolve));
questionType.value = "square3";
main.dispatch("click");
questionType.value = "algebra";
questionType.dispatch("change");
assert.equal(pending.length,2,"changing category while loading must request its question");
pending[1]({ok:true,json:async () => engine.generate("algebra")});
await waitForUI();
assert.ok(questionText.textContent.includes("x"),"new category must be shown");
assert.equal(getElement("directionBlock").hidden,true,"polynomial answers should use normal text entry");
assert.equal(answerInput.inputMode,"text");
pending[0]({ok:true,json:async () => engine.generate("square3")});
await waitForUI();
assert.ok(questionText.textContent.includes("x"),"stale question must not replace the new one");

now = 10000;
timeMode.value = "30";
timeMode.dispatch("change");
assert.equal(getElement("timerValue").textContent,"20.0","changing the limit must preserve elapsed time");
now = 31000;
answerInput.value = "1,2,3";
main.dispatch("click");
assert.ok(getElement("feedback").textContent.includes("समय पूरा"),"late answer must count as timeout");
assert.equal(solutionPanel.hidden,false,"solution should appear after the attempt");
assert.ok(getElement("solutionSteps").children.length >= 2);

let failedRequests = 0;
fetchQuestion = async () => { failedRequests += 1; throw new Error("static site"); };
questionType.value = "divisibility";
questionType.dispatch("change");
await waitForUI();
assert.equal(getElement("directionBlock").hidden,true,"written verdicts should use normal text entry");
assert.equal(answerInput.inputMode,"text");
const [number,divisor] = (questionText.textContent.match(/\d+/g) || []).map(Number);
let finalNumber = number;
while (finalNumber >= 100) finalNumber = Math.floor(finalNumber/10) + ((divisor+1)/10)*(finalNumber%10);
answerInput.value = String(finalNumber);
main.dispatch("click");
assert.ok(getElement("feedback").textContent.includes("शब्द लिखें"),"the final number alone is not a full answer");
answerInput.value = `${finalNumber},${finalNumber%divisor === 0 ? "विभाज्य" : "अविभाज्य"}`;
main.dispatch("click");
assert.ok(getElement("feedback").textContent.includes("सही!"),"the final number and written verdict should be accepted");
questionType.value = "division";
questionType.dispatch("change");
await waitForUI();
assert.equal(getElement("directionBlock").hidden,false,"number entry should restore direction controls");
questionType.value = "sqrt6";
questionType.dispatch("change");
await waitForUI();
assert.equal(failedRequests,1,"after an unavailable API, later questions should use the browser engine directly");

console.log(`Browser generator audit passed: ${engine.types.length * 500} random questions`);
console.log("Practice flow audit passed: reset, category race, timer, deadline, solutions, answer parsing");
