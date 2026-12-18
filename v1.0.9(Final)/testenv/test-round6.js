const { chromium } = require('playwright');
const URL = 'file:///home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html';
let pass = 0, fail = 0;
const ok = (condition, message) => { if (!condition) throw new Error(message); pass++; };
async function rendered(page) { await page.waitForFunction(() => document.querySelector('#phases')?.dataset.searchRendering === 'false', null, { timeout: 15000 }); }
async function settleJump(page) { await page.waitForTimeout(1280); }
async function assertJump(page, id, ideal, label) {
  await settleJump(page);
  const x = await page.evaluate(id => { const el=document.getElementById(id),r=el?.getBoundingClientRect(); return r&&{top:r.top,bottom:r.bottom,y:scrollY,loading:document.querySelector('#phases')?.dataset.searchRendering}; }, id);
  ok(!!x && x.loading === 'false', label + ': target is rendered');
  ok(Math.abs(x.top - ideal) <= 46 || (x.top >= 0 && x.bottom <= innerHeight), label + ': jump reaches new location (top=' + Math.round(x.top) + ', y=' + Math.round(x.y) + ')');
}
async function run(name, viewport) {
  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport });
  await context.addInitScript(() => localStorage.clear());
  const page = await context.newPage();
  const errors=[]; page.on('pageerror',e=>errors.push(String(e)));
  try {
    await page.goto(URL); await page.waitForTimeout(450);
    await page.locator('[data-act="edit-mode"]').first().click(); await rendered(page);

    const structure = await page.evaluate(() => {
      const phases=[...document.querySelectorAll('#phases > .phase')];
      const panels=[...document.querySelectorAll('.step-insert-panel')];
      const firstPanels=phases.map(ph=>ph.querySelector('.steps > .step-insert-panel'));
      const activePanel=firstPanels.find(Boolean);
      const order=activePanel?[...activePanel.querySelectorAll(':scope > .structure-insert-actions > *')].map(x=>x.classList.contains('step-create-group')?'step':x.classList.contains('phase-create-group')?'phase':x.classList.contains('phase-move-group')?'move':'other'):[];
      const bg=getComputedStyle(activePanel).backgroundImage;
      const stepBg=getComputedStyle(activePanel?.querySelector('.structure-step-btn')).backgroundImage;
      const phaseBg=getComputedStyle(activePanel?.querySelector('.structure-phase-btn')).backgroundImage;
      return {
        phases:phases.length, panels:panels.length, phaseMoves:document.querySelectorAll('.phase-move-group').length,
        noOldMoveBar:document.querySelectorAll('.editbar [data-act="move-phase"]').length===0,
        firstHasAll: firstPanels.every(p=>p&&!!p.querySelector('.step-create-group')&&!!p.querySelector('.phase-create-group')&&!!p.querySelector('.phase-move-group')),
        laterHaveNoDuplicateMoves: panels.filter(p=>!firstPanels.includes(p)).every(p=>!p.querySelector('.phase-move-group')),
        order,bg,stepBg,phaseBg,
        panelFits: (()=>{const r=activePanel?.getBoundingClientRect();return !!r&&r.width<=innerWidth+1})()
      };
    });
    ok(structure.panels > 0 && structure.phaseMoves === structure.phases, name + ': exactly one merged Phase move group appears at the start of each Phase');
    ok(structure.firstHasAll && structure.laterHaveNoDuplicateMoves, name + ': creation controls stay before every Step while Phase controls are not duplicated');
    ok(structure.noOldMoveBar, name + ': former standalone Phase move block is removed');
    ok(structure.order.join(',') === 'step,phase,move', name + ': merged control order is Step insertion, Phase insertion, then Phase up/down');
    ok(structure.bg.includes('gradient') && structure.stepBg.includes('gradient') && structure.phaseBg.includes('gradient'), name + ': creation blocks and buttons have distinct eye-catching gradient styling');
    ok(structure.panelFits, name + ': merged panel fits responsive viewport width');

    // Move a Phase upward from its merged local control and verify focused navigation to its new index.
    const phaseId = await page.evaluate(() => document.querySelectorAll('#phases > .phase')[4].dataset.phase);
    await page.evaluate(id=>{const p=document.querySelector('.phase[data-phase="'+id+'"]'); if(!p.classList.contains('open'))p.querySelector('.ph-head').click();}, phaseId);
    await page.waitForTimeout(80);
    const phaseStart = page.locator('.phase[data-phase="'+phaseId+'"] .steps > .step-insert-panel').first();
    await phaseStart.scrollIntoViewIfNeeded();
    await phaseStart.locator('.phase-move-group [data-dir="-1"]').click();
    await rendered(page);
    const movedPhase = await page.evaluate(id=>{const p=document.getElementById(id),all=[...document.querySelectorAll('#phases > .phase')];return {index:all.indexOf(p),num:p?.querySelector('.ph-num')?.textContent.trim()};},phaseId);
    ok(movedPhase.index === 3, name + ': Phase move-up changes its real position');
    await assertJump(page, phaseId, 106, name + ': moved Phase');

    // Move an existing Step up, then assert its Phase-local order and focused navigation.
    const stepMove = await page.evaluate(id=>{const p=document.getElementById(id),a=[...p.querySelectorAll('.steps > .step')],s=a[4];return {id:s.id,before:a.indexOf(s)};},phaseId);
    await page.locator('.step#'+stepMove.id+' [data-act="move-step"][data-dir="-1"]').click();
    await rendered(page);
    const movedStepIndex=await page.evaluate(({ph,st})=>[...document.getElementById(ph).querySelectorAll('.steps > .step')].indexOf(document.getElementById(st)),{ph:phaseId,st:stepMove.id});
    ok(movedStepIndex === stepMove.before-1, name + ': Step move-up changes its real position');
    await assertJump(page, stepMove.id, 128, name + ': moved Step');

    // Move an existing Sub Step up, including the exact index it now occupies and its focused navigation.
    const subMove=await page.evaluate(st=>{const s=document.getElementById(st),a=[...s.querySelectorAll(':scope > .subs > .sub')],x=a[3];return {id:x.id,before:a.indexOf(x),stepId:s.id};},stepMove.id);
    await page.locator('.sub#'+subMove.id+' [data-act="move-sub"][data-dir="-1"]').click();
    await rendered(page);
    const movedSubIndex=await page.evaluate(({st,sb})=>[...document.getElementById(st).querySelectorAll(':scope > .subs > .sub')].indexOf(document.getElementById(sb)),{st:subMove.stepId,sb:subMove.id});
    ok(movedSubIndex === subMove.before-1, name + ': Sub Step move-up changes its real position');
    await assertJump(page, subMove.id, 150, name + ': moved Sub Step');

    // Confirm Phase deletion in situ: no scroll-to-top and the confirmation is a child of the selected Phase.
    await page.evaluate(id=>{
      document.documentElement.classList.add('nav-stable');
      const e=document.getElementById(id),r=e.getBoundingClientRect();
      window.scrollTo(0,Math.max(0,scrollY+r.top-120));
      setTimeout(()=>document.documentElement.classList.remove('nav-stable'),20);
    },phaseId);
    await page.waitForTimeout(80);
    const deleteButton=page.locator('.phase#'+phaseId+' [data-act="del-phase"]');
    await deleteButton.scrollIntoViewIfNeeded();
    const beforeY=await page.evaluate(()=>scrollY);
    await deleteButton.click();
    await page.locator('.phase#'+phaseId+' > .inline-confirm').waitFor({state:'visible'});
    const localConfirm=await page.evaluate(({id,beforeY})=>{const p=document.getElementById(id),c=p?.querySelector(':scope > .inline-confirm'),r=c?.getBoundingClientRect();return {sameHost:!!c&&c.closest('.phase')===p,first:!!c&&p.firstElementChild===c,delta:Math.abs(scrollY-beforeY),top:r?.top,bottom:r?.bottom};},{id:phaseId,beforeY});
    ok(localConfirm.sameHost && localConfirm.first, name + ': Phase confirmation is anchored inside the selected Phase');
    ok(localConfirm.delta <= 3, name + ': Phase delete confirmation leaves current scroll position unchanged');
    ok(localConfirm.top >= -1 && localConfirm.bottom <= viewport.height+1, name + ': local confirmation is visible where deletion was requested');
    await page.locator('.phase#'+phaseId+' [data-confirm-no]').click();
    ok((await page.evaluate(()=>scrollY)) >= beforeY-3 && (await page.evaluate(()=>scrollY)) <= beforeY+3, name + ': cancelling local confirmation does not move the page');
    ok(errors.length===0,name+': no runtime errors');
  } finally { await context.close(); await browser.close(); }
}
(async()=>{
  for (const [name,viewport] of [['Desktop 1440×900',{width:1440,height:900}],['Tablet 820×1180',{width:820,height:1180}],['Mobile 390×844',{width:390,height:844}]]) {
    try { await run(name,viewport); console.log('PASS',name); } catch(e) { fail++; console.error('FAIL',name+':',e.message); }
  }
  console.log(`round6: ${pass} passed, ${fail} failed`); process.exit(fail?1:0);
})();
