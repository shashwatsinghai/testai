// Real browser verification of the file-openable reader, animation and SVG previews.
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const runtime='C:/Users/AnshK/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const {chromium}=require(runtime+'/playwright'),sharp=require(runtime+'/sharp');
const root=path.resolve(__dirname,'..'),qa=path.join(root,'reports/testing_visual_qa');fs.mkdirSync(qa,{recursive:true});
const assert=(condition,message)=>{if(!condition)throw Error(message)};
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'msedge'});
 const page=await browser.newPage({viewport:{width:1180,height:850}}),errors=[];
 page.on('pageerror',e=>errors.push(String(e)));
 await page.goto(pathToFileURL(path.join(root,'START_HERE.html')).href);
 assert(await page.locator('article.question').count()===117,'Chapter 5 record coverage');
 await page.selectOption('#chapter','6');assert(await page.locator('article.question').count()===109,'Chapter 6 record coverage');
 await page.selectOption('#chapter','7');assert(await page.locator('article.question').count()===91,'Chapter 7 record coverage');
 const figure=page.locator('[data-qid=ch07_pp_9] .gallery img');
 assert((await figure.getAttribute('src')).includes('ch04_p20_4_26'),'Recovered original figure linked');
 await page.selectOption('#chapter','8');assert(await page.locator('article.question').count()===81,'Chapter 8 record coverage');
 await page.fill('#search','Dhruva');assert(await page.locator('article.question').count()>0,'Search returns Dhruva');
 await page.fill('#search','');await page.check('#needs');
 const count=await page.locator('article.question').count();assert(count===1,'Only film report requires input in Chapter 8');
 await page.uncheck('#needs');await page.screenshot({path:path.join(qa,'reader-desktop.png')});
 await page.setViewportSize({width:390,height:844});await page.screenshot({path:path.join(qa,'reader-mobile.png')});
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Reader mobile overflow');
 await page.goto(pathToFileURL(path.join(root,'activities/atomic-models.html')).href);
 for(const [label,title] of [['Dalton','Dalton'],['Thomson','Thomson'],['Rutherford','Rutherford'],['Bohr','Bohr']]){
  await page.getByRole('button',{name:label,exact:true}).click();assert((await page.locator('#name').innerText()).startsWith(title),'Model selection '+label);
 }
 const before=await page.locator('#drawing').innerHTML();await page.getByRole('button',{name:'Play',exact:true}).click();await page.waitForTimeout(220);
 assert(before!==await page.locator('#drawing').innerHTML(),'Electron animation advances');await page.getByRole('button',{name:'Pause',exact:true}).click();
 await page.screenshot({path:path.join(qa,'atomic-mobile.png')});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Atomic mobile overflow');
 await page.setViewportSize({width:1180,height:850});await page.screenshot({path:path.join(qa,'atomic-desktop.png')});
 await browser.close();assert(!errors.length,'No browser errors: '+errors.join('; '));
 const ids=JSON.parse(fs.readFileSync(path.join(root,'generator/testing_asset_ids.json'))),index=JSON.parse(fs.readFileSync(path.join(root,'images/index.json')));
 const previews=[];
 for(const [qid,id] of Object.entries(ids)){
  const src=path.join(root,index[id].path),dst=path.join(qa,qid+'.png');
  await sharp(src).resize({width:700,height:470,fit:'contain',background:'white'}).png().toFile(dst);
  previews.push(dst);
 }
 await sharp({create:{width:1400,height:1410,channels:3,background:'white'}}).composite(previews.map((p,i)=>({input:p,left:(i%2)*700,top:Math.floor(i/2)*470}))).png().toFile(path.join(qa,'science-assets.png'));
 fs.writeFileSync(path.join(root,'reports/testing_browser_smoke.json'),JSON.stringify({checked_at:new Date().toISOString(),status:'passed',chapter_record_counts:[117,109,91,81],checks:['reader file-open without a server','all chapter selectors','text search','needs-input filter','recovered original Figure4.26 link','all four historical model selectors','electron play/pause','reader and animation mobile width','no JavaScript page errors','registered assets independently rasterized for visual inspection'],screenshots:fs.readdirSync(qa).map(p=>'reports/testing_visual_qa/'+p)},null,2)+'\n');
 console.log('Reader and animation browser checks passed; scientific asset previews saved.');
})().catch(e=>{console.error(e);process.exit(1)});
