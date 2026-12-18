const { chromium } = require('playwright');
const path = '/home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html';
const url = 'file://' + path;
const P = '۰۱۲۳۴۵۶۷۸۹';
const fa = n => String(n).replace(/\d/g, d => P[Number(d)]);
let passed = 0, failed = 0;
function ok(cond, message) {
  if (!cond) throw new Error(message);
  passed++;
}
async function rendered(page) {
  await page.waitForFunction(() => document.querySelector('#phases')?.dataset.searchRendering === 'false', null, { timeout: 15000 });
}
async function settleFocus(page) {
  await page.waitForTimeout(1280); // render navigator has a final 1100 ms layout-stability pass
}
async function visibleJump(page, id, expectedTop, label) {
  await settleFocus(page);
  const info = await page.evaluate(({ id }) => {
    const e = document.getElementById(id), r = e && e.getBoundingClientRect();
    return e && r ? { top: r.top, bottom: r.bottom, y: window.scrollY, searching: document.querySelector('#phases')?.dataset.searchRendering } : null;
  }, { id });
  ok(!!info, label + ': target exists');
  ok(info.searching === 'false', label + ': async rendering completed');
  ok(Math.abs(info.top - expectedTop) <= 45 || (info.top >= 0 && info.bottom <= 900), label + ': page jumped to new item (top=' + Math.round(info.top) + ', scrollY=' + Math.round(info.y) + ')');
}
async function clickConfirm(page) {
  await page.locator('[data-confirm-yes]').waitFor({ state: 'visible', timeout: 6000 });
  await page.locator('[data-confirm-yes]').click();
  await rendered(page);
}
async function runCase(name, viewport) {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ viewport });
  await context.addInitScript(() => localStorage.clear());
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  try {
    await page.goto(url, { waitUntil: 'load' });
    await page.waitForTimeout(450);
    await page.locator('[data-act="edit-mode"]').first().click();
    await rendered(page);

    const initial = await page.evaluate(() => ({
      phases: document.querySelectorAll('#phases > .phase').length,
      globalFirst: document.querySelector('#phases')?.firstElementChild?.matches('.phase-create-panel'),
      stepCount: document.querySelectorAll('.step').length,
      panels: document.querySelectorAll('.step-insert-panel').length,
      subPanels: document.querySelectorAll('.sub-insert-panel').length,
      oldPhaseStepControls: document.querySelectorAll('.editbar [data-act="add-phase"], .editbar [data-act="add-step"]').length,
      panelsBeforeSteps: [...document.querySelectorAll('.step')].every(s => s.previousElementSibling?.classList.contains('step-insert-panel')),
      subPositioned: [...document.querySelectorAll('.step')].every(s => !!s.querySelector(':scope > .tip + .sub-insert-panel + .subs')),
      panelControls: [...document.querySelectorAll('.step-insert-panel')].every(p => !!p.querySelector('[data-act="add-phase"]') && !!p.querySelector('[data-act="add-step"]') && p.querySelectorAll('[data-insert-position]').length === 2),
      subControls: [...document.querySelectorAll('.sub-insert-panel')].every(p => !!p.querySelector('[data-act="add-sub"]') && !!p.querySelector('[data-act="add-tip"]') && p.querySelectorAll('[data-insert-position="sub"]').length === 1),
      globalVisible: (() => { const r = document.querySelector('.phase-create-panel')?.getBoundingClientRect(); return !!r && r.width > 0 && r.width <= innerWidth + 1; })()
    }));
    ok(initial.globalFirst, name + ': global Phase creation block is first in main');
    ok(initial.globalVisible, name + ': global Phase creation control fits visible responsive width');
    ok(initial.stepCount > 0 && initial.panels === initial.stepCount, name + ': exactly one Phase+Step block is before every Step');
    ok(initial.subPanels === initial.stepCount && initial.subPositioned, name + ': Sub Step block is below tip and above first Sub Step in every Step');
    ok(initial.panelControls && initial.subControls, name + ': moved blocks retain all requested creation controls');
    ok(initial.oldPhaseStepControls === 0, name + ': legacy per-Phase Step/Phase controls are removed');

    // Global Phase insertion in position 7, then immediate exact navigation and sidebar numbering.
    const beforePhase = initial.phases;
    const global = page.locator('#phases > .phase-create-panel');
    await global.locator('[data-insert-position="phase"]').fill('7');
    await global.locator('[data-act="add-phase"]').click();
    await rendered(page);
    const phaseAdd = await page.evaluate(() => {
      const phases = [...document.querySelectorAll('#phases > .phase')];
      const ph = phases.find(x => /^ph-/.test(x.id));
      return { id: ph?.id, index: phases.indexOf(ph), count: phases.length, pageNum: ph?.querySelector('.ph-num')?.textContent.trim(), sideNum: document.querySelector('#sideNavList [data-id="' + ph?.id + '"] .nav-num')?.textContent.trim() };
    });
    ok(phaseAdd.count === beforePhase + 1 && phaseAdd.index === 6, name + ': Phase is created in requested position 7');
    ok(phaseAdd.pageNum === 'فاز ' + fa(7) && phaseAdd.sideNum === 'فاز ' + fa(7), name + ': Phase number updates on page and sidebar in real time');
    await visibleJump(page, phaseAdd.id, 106, name + ': Phase position 7');

    // Step insertion specifically in Phase 5 at position 4, from the moved pre-Step panel.
    const stepTarget = await page.evaluate(() => document.querySelectorAll('#phases > .phase')[4].dataset.phase);
    await page.evaluate(id => { const p = document.querySelector('.phase[data-phase="' + id + '"]'); if (!p.classList.contains('open')) p.querySelector('.ph-head').click(); }, stepTarget);
    await page.waitForTimeout(100);
    const phaseFive = page.locator('.phase[data-phase="' + stepTarget + '"]');
    const fourthPanel = phaseFive.locator('.steps > .step-insert-panel').nth(3);
    await fourthPanel.scrollIntoViewIfNeeded();
    await fourthPanel.locator('[data-insert-position="step"]').fill('4');
    await fourthPanel.locator('[data-act="add-step"]').click();
    await rendered(page);
    const stepAdd = await page.evaluate(id => {
      const ph = document.querySelector('.phase[data-phase="' + id + '"]');
      const steps = [...ph.querySelectorAll('.steps > .step')];
      const st = steps.find(x => /^st-/.test(x.id));
      const phaseIndex = [...document.querySelectorAll('#phases > .phase')].indexOf(ph);
      return { id: st?.id, index: steps.indexOf(st), count: steps.length, phaseIndex, pageNum: st?.querySelector('.st-num')?.textContent.trim() };
    }, stepTarget);
    ok(stepAdd.index === 3, name + ': Step is created in Phase 5 / requested position 4');
    ok(stepAdd.pageNum === fa(stepAdd.phaseIndex + 1) + '.' + fa(4), name + ': Step number is immediately recalculated on page');
    await visibleJump(page, stepAdd.id, 128, name + ': Step position 4');

    // Sidebar tree, opened only for inspection, must show the live generated Step number.
    await page.locator('#sideNavList [data-act="side-phase-toggle"][data-id="' + stepTarget + '"]').click();
    const sideStepNumber = await page.locator('#sideNavList .navstep[data-id="' + stepAdd.id + '"] .ns-num').textContent();
    ok(sideStepNumber.trim() === stepAdd.pageNum, name + ': Sidebar shows the recalculated new Step number');

    // Sub Step insertion specifically in Phase 3 / Step 7 at position 3.
    const subTarget = await page.evaluate(() => {
      const ph = document.querySelectorAll('#phases > .phase')[2];
      return { phId: ph.dataset.phase, stepId: ph.querySelectorAll('.steps > .step')[6]?.id };
    });
    ok(!!subTarget.stepId, name + ': fixture has Step 7 for the requested Sub Step position test');
    await page.evaluate(id => { const p = document.querySelector('.phase[data-phase="' + id + '"]'); if (!p.classList.contains('open')) p.querySelector('.ph-head').click(); }, subTarget.phId);
    await page.waitForTimeout(100);
    const subStep = page.locator('.step#' + subTarget.stepId);
    await subStep.scrollIntoViewIfNeeded();
    await subStep.locator('.sub-insert-panel [data-insert-position="sub"]').fill('3');
    await subStep.locator('.sub-insert-panel [data-act="add-sub"]').click();
    await rendered(page);
    const subAdd = await page.evaluate(({ phId, stepId }) => {
      const ph = document.querySelector('.phase[data-phase="' + phId + '"]');
      const st = document.getElementById(stepId), subs = [...st.querySelectorAll(':scope > .subs > .sub')];
      const sub = subs.find(x => /^sb-/.test(x.id));
      const phaseIndex = [...document.querySelectorAll('#phases > .phase')].indexOf(ph);
      const stepIndex = [...ph.querySelectorAll('.steps > .step')].indexOf(st);
      return { id: sub?.id, index: subs.indexOf(sub), count: subs.length, phaseIndex, stepIndex, pageNum: sub?.querySelector('.sub-num')?.textContent.trim(), nextNum: subs[3]?.querySelector('.sub-num')?.textContent.trim() };
    }, subTarget);
    ok(subAdd.index === 2, name + ': Sub Step is created in Phase 3 / Step 7 / requested position 3');
    const expectedSubNum = fa(subAdd.phaseIndex + 1) + '.' + fa(subAdd.stepIndex + 1) + '.' + fa(3);
    ok(subAdd.pageNum === expectedSubNum, name + ': Sub Step number recalculates in real time on page');
    ok(!subAdd.nextNum || subAdd.nextNum === fa(subAdd.phaseIndex + 1) + '.' + fa(subAdd.stepIndex + 1) + '.' + fa(4), name + ': later Sub Step is renumbered immediately');
    await visibleJump(page, subAdd.id, 150, name + ': Sub Step position 3');

    // Open the relevant branch and verify the sidebar's live Sub Step label too.
    await page.locator('#sideNavList [data-act="side-phase-toggle"][data-id="' + subTarget.phId + '"]').click();
    await page.locator('#sideNavList [data-act="side-step-toggle"][data-id="' + subTarget.stepId + '"]').click();
    const sideSubNumber = await page.locator('#sideNavList .navsub[data-id="' + subAdd.id + '"] .nsub-num').textContent();
    ok(sideSubNumber.trim() === expectedSubNum, name + ': Sidebar shows the recalculated new Sub Step number');

    // Deleting each newly added entity verifies immediate real-time renumbering in page and tree.
    await page.locator('.sub#' + subAdd.id + ' [data-act="del-sub"]').click();
    await rendered(page);
    const subDelete = await page.evaluate(({ stepId, deadId }) => ({
      missing: !document.getElementById(deadId),
      nums: [...document.getElementById(stepId).querySelectorAll(':scope > .subs > .sub-num')].map(x => x.textContent.trim()),
      sideMissing: !document.querySelector('#sideNavList .navsub[data-id="' + deadId + '"]')
    }), { stepId: subTarget.stepId, deadId: subAdd.id });
    ok(subDelete.missing && subDelete.sideMissing, name + ': deleting Sub Step updates page and sidebar instantly');
    ok(subDelete.nums.every((n, i) => n.endsWith('.' + fa(i + 1))), name + ': remaining Sub Steps renumber after deletion');

    await page.locator('.step#' + stepAdd.id + ' [data-act="del-step"]').click();
    await clickConfirm(page);
    const stepDelete = await page.evaluate(({ phId, deadId }) => ({
      missing: !document.getElementById(deadId),
      nums: [...document.querySelector('.phase[data-phase="' + phId + '"]').querySelectorAll('.steps > .step > .st-head .st-num')].map(x => x.textContent.trim()),
      sideMissing: !document.querySelector('#sideNavList .navstep[data-id="' + deadId + '"]')
    }), { phId: stepTarget, deadId: stepAdd.id });
    ok(stepDelete.missing && stepDelete.sideMissing, name + ': deleting Step updates page and sidebar instantly');
    ok(stepDelete.nums.every((n, i) => n.endsWith('.' + fa(i + 1))), name + ': remaining Steps renumber after deletion');

    await page.locator('.phase#' + phaseAdd.id + ' [data-act="del-phase"]').click();
    await clickConfirm(page);
    const phaseDelete = await page.evaluate(deadId => ({
      missing: !document.getElementById(deadId),
      pageNums: [...document.querySelectorAll('#phases > .phase .ph-num')].map(x => x.textContent.trim()),
      sideNums: [...document.querySelectorAll('#sideNavList .nav-num')].map(x => x.textContent.trim())
    }), phaseAdd.id);
    ok(phaseDelete.missing, name + ': deleting Phase updates the page instantly');
    const normalPageNums = phaseDelete.pageNums.filter(n => n.startsWith('فاز '));
    const normalSideNums = phaseDelete.sideNums.filter(n => n.startsWith('فاز '));
    ok(normalPageNums.every((n, i) => n === 'فاز ' + fa(i + 1)) && normalSideNums.every((n, i) => n === 'فاز ' + fa(i + 1)) && normalPageNums.join('|') === normalSideNums.join('|'), name + ': Phase numbers stay synchronized between page and sidebar after deletion');
    ok(errors.length === 0, name + ': no runtime errors');
  } finally {
    await context.close();
    await browser.close();
  }
}
(async () => {
  const cases = [
    ['Desktop 1440×900', { width: 1440, height: 900 }],
    ['Tablet 820×1180', { width: 820, height: 1180 }],
    ['Mobile 390×844', { width: 390, height: 844 }]
  ];
  for (const [name, viewport] of cases) {
    try { await runCase(name, viewport); console.log('PASS', name); }
    catch (e) { failed++; console.error('FAIL', name + ':', e.message); }
  }
  console.log(`round5: ${passed} passed, ${failed} failed`);
  process.exit(failed ? 1 : 0);
})();
