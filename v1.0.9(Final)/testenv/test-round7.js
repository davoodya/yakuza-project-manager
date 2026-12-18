const { chromium } = require('playwright');
const URL='file:///home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html';
let pass=0,fail=0;
function ok(v,m){if(!v)throw new Error(m);pass++;}
async function rendered(page){await page.waitForFunction(()=>document.querySelector('#phases')?.dataset.searchRendering==='false',null,{timeout:15000});}
async function goToStep(page,phId,stepId){
  await page.evaluate(id=>{const p=document.querySelector('.phase[data-phase="'+id+'"]');if(!p.classList.contains('open'))p.querySelector('.ph-head').click();},phId);
  await page.locator('.step#'+stepId).scrollIntoViewIfNeeded(); await page.waitForTimeout(150);
}
async function goToSub(page,phId,stepId,subId){
  await goToStep(page,phId,stepId);
  await page.locator('.sub#'+subId).scrollIntoViewIfNeeded(); await page.waitForTimeout(150);
}
async function fresh(browser,viewport){const c=await browser.newContext({viewport});await c.addInitScript(()=>localStorage.clear());const p=await c.newPage(),errors=[];p.on('pageerror',e=>errors.push(String(e)));await p.goto(URL);await p.waitForTimeout(450);await p.locator('[data-act="edit-mode"]').first().click();await rendered(p);return {c,p,errors};}
async function run(name,viewport){
 const browser=await chromium.launch();
 try{
  // Local Step confirmation: cancel and successful deletion must never relocate the viewport.
  let {c,p,errors}=await fresh(browser,viewport);
  const target=await p.evaluate(()=>{const ph=document.querySelectorAll('#phases > .phase')[2];return {phId:ph.dataset.phase,stepId:ph.querySelectorAll('.steps > .step')[4].id};});
  await goToStep(p,target.phId,target.stepId);
  const before=await p.evaluate(()=>scrollY);
  // Dispatch at the already-visible control: unlike Playwright's auto-scroll, this reflects a real click in place.
  await p.evaluate(id=>document.querySelector('.step#'+id+' [data-act="del-step"]').click(),target.stepId);
  await p.locator('.step#'+target.stepId+' > .inline-confirm').waitFor({state:'visible'});
  const prompt=await p.evaluate(({id,before})=>{const s=document.getElementById(id),q=s?.querySelector(':scope > .inline-confirm'),r=q?.getBoundingClientRect();return {local:!!q&&q.closest('.step')===s,afterHead:!!q&&s.querySelector(':scope > .st-head')?.nextElementSibling===q,delta:Math.abs(scrollY-before),fits:!!r&&r.left>=-1&&r.right<=innerWidth+1&&r.top>=-1&&r.bottom<=innerHeight+1,rect:r&&[r.left,r.top,r.right,r.bottom],vw:innerWidth,vh:innerHeight};},{id:target.stepId,before});
  ok(prompt.local&&prompt.afterHead,name+': Step confirmation is injected directly below the selected Step header');
  ok(prompt.delta<=3,name+': opening Step confirmation does not change scroll position');
  ok(prompt.fits,name+': local Step confirmation is responsive and visible '+JSON.stringify(prompt));
  await p.evaluate(id=>document.querySelector('.step#'+id+' [data-confirm-no]').click(),target.stepId);await p.waitForTimeout(80);
  ok(Math.abs((await p.evaluate(()=>scrollY))-before)<=3,name+': cancelling Step deletion keeps the exact location');
  await p.evaluate(id=>document.querySelector('.step#'+id+' [data-act="del-step"]').click(),target.stepId);await p.evaluate(id=>document.querySelector('.step#'+id+' [data-confirm-yes]').click(),target.stepId);await rendered(p);await p.waitForTimeout(350);
  const afterDelete=await p.evaluate(({id,before})=>({gone:!document.getElementById(id),delta:Math.abs(scrollY-before),before,y:scrollY,stable:!document.documentElement.classList.contains('nav-stable')}),{id:target.stepId,before});
  ok(afterDelete.gone,name+': Step is deleted after local confirmation');
  ok(afterDelete.delta<=3,name+': successful Step deletion keeps the current viewport '+JSON.stringify(afterDelete));
  ok(afterDelete.stable,name+': temporary layout stabilization releases after Step deletion');
  ok(errors.length===0,name+': Step deletion causes no runtime errors');
  await c.close();

  // Sub Step deletion: it has no confirmation but must preserve the exact same local viewport.
  ({c,p,errors}=await fresh(browser,viewport));
  const subTarget=await p.evaluate(()=>{const ph=document.querySelectorAll('#phases > .phase')[3],s=ph.querySelectorAll('.steps > .step')[4],sub=s.querySelectorAll(':scope > .subs > .sub')[3];return {phId:ph.dataset.phase,stepId:s.id,subId:sub.id};});
  await goToSub(p,subTarget.phId,subTarget.stepId,subTarget.subId);
  const beforeSub=await p.evaluate(()=>scrollY);
  await p.evaluate(id=>document.querySelector('.sub#'+id+' [data-act="del-sub"]').click(),subTarget.subId);await rendered(p);await p.waitForTimeout(350);
  const afterSub=await p.evaluate(({id,before})=>({gone:!document.getElementById(id),delta:Math.abs(scrollY-before),stable:!document.documentElement.classList.contains('nav-stable'),phase:document.elementFromPoint(innerWidth/2,Math.min(300,innerHeight/2))?.closest('.phase')?.id||''}),{id:subTarget.subId,before:beforeSub});
  ok(afterSub.gone,name+': selected Sub Step is deleted');
  ok(afterSub.delta<=3,name+': Sub Step deletion keeps the current viewport instead of jumping elsewhere');
  ok(afterSub.stable,name+': temporary layout stabilization releases after Sub Step deletion');
  ok(errors.length===0,name+': Sub Step deletion causes no runtime errors');
  await c.close();
 }finally{await browser.close();}
}
(async()=>{for(const [n,v] of [['Desktop 1440×900',{width:1440,height:900}],['Tablet 820×1180',{width:820,height:1180}],['Mobile 390×844',{width:390,height:844}]]){try{await run(n,v);console.log('PASS',n);}catch(e){fail++;console.error('FAIL',n+':',e.message);}}console.log(`round7: ${pass} passed, ${fail} failed`);process.exit(fail?1:0);})();
