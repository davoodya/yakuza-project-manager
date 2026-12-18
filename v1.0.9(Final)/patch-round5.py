from pathlib import Path
p=Path('/home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html')
s=p.read_text(encoding='utf-8')
ops=[
(
""".editbar{
  display:none;align-items:center;gap:8px;flex-wrap:wrap;padding:9px 14px;
  background:linear-gradient(135deg,rgba(251,191,36,.10),rgba(251,113,133,.06));
  border-top:1px solid rgba(251,191,36,.22);border-bottom:1px solid rgba(251,191,36,.22);
  font-size:calc(11.5px * var(--font-scale,1));color:#ffe6b0;
}
body.editing .editbar{display:flex}
body.editing .acts{display:flex}
.acts-edit{display:none;gap:6px;flex-wrap:wrap}
body.editing .acts-edit{display:flex}""",
""".editbar{
  display:none;align-items:center;gap:8px;flex-wrap:wrap;padding:9px 14px;
  background:linear-gradient(135deg,rgba(45,212,191,.10),rgba(99,102,241,.08));
  border-top:1px solid rgba(45,212,191,.28);border-bottom:1px solid rgba(99,102,241,.24);
  font-size:calc(11.5px * var(--font-scale,1));color:#c9fff6;
}
body.editing .editbar{display:flex}
body.editing .acts{display:flex}
.acts-edit{display:none;gap:6px;flex-wrap:wrap}
body.editing .acts-edit{display:flex}

/* Clear, high-contrast structural creation panels used only in main-page edit mode. */
.structure-insert{display:flex;align-items:center;justify-content:space-between;gap:10px;min-width:0;padding:10px 12px;border:1px solid rgba(45,212,191,.42);border-radius:13px;background:linear-gradient(135deg,rgba(20,70,78,.42),rgba(35,47,89,.34));box-shadow:inset 0 1px rgba(255,255,255,.035)}
.structure-insert-heading{display:flex;align-items:center;gap:8px;min-width:0;color:#d9fffa}
.structure-insert-heading>.ic{width:17px;height:17px;color:#5eead4;flex:0 0 auto}
.structure-insert-heading>span{display:flex;flex-direction:column;min-width:0;line-height:1.55}
.structure-insert-heading b{font-size:calc(11.5px * var(--font-scale,1));font-weight:700}
.structure-insert-heading small{font-size:calc(9.5px * var(--font-scale,1));color:#a7c9d4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.structure-insert-actions{display:flex;align-items:center;justify-content:flex-end;gap:6px;flex-wrap:wrap;min-width:0}
.structure-insert .insert-action-group{padding:3px;border:1px solid rgba(94,234,212,.18);border-radius:10px;background:rgba(4,17,28,.42);gap:4px}
.structure-insert .insert-position{border-color:rgba(94,234,212,.28);background:rgba(4,17,28,.62);color:#b6dbe3}
.structure-insert .insert-position input{border-color:rgba(94,234,212,.28);background:rgba(3,13,23,.92)}
.structure-create-btn{min-height:31px;white-space:nowrap;color:#dffff9;border-color:rgba(45,212,191,.42);background:rgba(45,212,191,.13)}
.structure-create-btn:hover{background:rgba(45,212,191,.23);border-color:rgba(94,234,212,.72)}
.phase-create-panel{margin:0 0 2px;border-color:rgba(99,102,241,.48);background:linear-gradient(135deg,rgba(49,46,129,.30),rgba(20,78,89,.38))}
.phase-create-panel .structure-create-btn{min-height:34px;font-weight:700}
.step-insert-panel{margin:0}
.sub-insert-panel{margin:10px 14px 0;padding:8px 10px;border-radius:11px}
.sub-insert-panel .structure-insert-heading b{font-size:calc(10.5px * var(--font-scale,1))}
.sub-insert-panel .structure-insert-heading small{display:none}
.sub-insert-panel .structure-create-btn{min-height:29px}
.sub-insert-panel .structure-tip-btn{min-height:29px;white-space:nowrap}
"""
),
(
"""  .phase-add-actions .phase-add-btn{flex:1 1 auto;min-width:0;padding:4px 5px;font-size:10px;gap:3px}
  .acts,.acts-edit{gap:5px}""",
"""  .phase-add-actions .phase-add-btn{flex:1 1 auto;min-width:0;padding:4px 5px;font-size:10px;gap:3px}
  .structure-insert{align-items:stretch;flex-direction:column;gap:7px;padding:8px 9px}
  .structure-insert-heading{width:100%}
  .structure-insert-heading small{white-space:normal}
  .structure-insert-actions{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);width:100%;gap:5px}
  .structure-insert .insert-action-group{width:100%;min-width:0;gap:3px;padding:3px}
  .structure-insert .insert-position{gap:2px;padding:2px 3px}
  .structure-insert .insert-position>span{display:none}
  .structure-insert .insert-position input{width:35px;min-width:35px;height:28px}
  .structure-insert .structure-create-btn{min-width:0;flex:1 1 auto;padding:4px 5px;font-size:10px;gap:3px}
  .phase-create-panel .structure-insert-actions{display:flex;justify-content:flex-start}
  .phase-create-panel .insert-action-group{width:auto;max-width:100%}
  .sub-insert-panel{margin:8px 8px 0;padding:7px 8px}
  .sub-insert-panel .structure-insert-actions{display:flex;justify-content:flex-start}
  .sub-insert-panel .insert-action-group{width:auto;max-width:100%}
  .sub-insert-panel .structure-tip-btn{min-height:28px;padding:3px 6px;font-size:10px}
  .acts,.acts-edit{gap:5px}"""
),
(
"""  .phase-add-actions .phase-add-btn{font-size:9px}
}
@media(max-width:720px){""",
"""  .phase-add-actions .phase-add-btn{font-size:9px}
  .structure-insert{padding:7px}
  .structure-insert-heading b{font-size:10.5px}
  .structure-insert-heading small{font-size:9px}
  .structure-insert .insert-position input{width:31px;min-width:31px}
  .structure-insert .structure-create-btn{font-size:9px;padding-inline:4px}
}
@media(max-width:720px){"""
),
(
"""  function insertPositionControl(kind, max) {
    const labels = { phase:'فاز', step:'مرحله', sub:'زیرمرحله' };
    const label = labels[kind] || 'مورد';
    return '<label class="insert-position" title="شماره محل درج از ۱ تا ' + fa(max) + '؛ خالی یعنی افزودن عادی">' +
      '<span>محل درج</span><input type="text" inputmode="numeric" pattern="[0-9۰-۹٠-٩]*" maxlength="6" data-insert-position="' + kind + '" aria-label="محل درج ' + label + '" placeholder="خالی" autocomplete="off" autocapitalize="off"></label>';
  }

  function notePanel""",
"""  function insertPositionControl(kind, max) {
    const labels = { phase:'فاز', step:'مرحله', sub:'زیرمرحله' };
    const label = labels[kind] || 'مورد';
    return '<label class="insert-position" title="شماره محل درج از ۱ تا ' + fa(max) + '؛ خالی یعنی افزودن عادی">' +
      '<span>محل درج</span><input type="text" inputmode="numeric" pattern="[0-9۰-۹٠-٩]*" maxlength="6" data-insert-position="' + kind + '" aria-label="محل درج ' + label + '" placeholder="خالی" autocomplete="off" autocapitalize="off"></label>';
  }
  function phaseCreatePanel() {
    return '<section class="structure-insert phase-create-panel" data-structure-insert="phase" aria-label="ساخت فاز جدید">' +
      '<div class="structure-insert-heading">' + I('plus') + '<span><b>ساخت فاز جدید</b><small>شماره محل درج را وارد کن؛ سپس فاز دقیقاً همان جا ساخته می شود.</small></span></div>' +
      '<div class="structure-insert-actions"><span class="insert-action-group">' + insertPositionControl('phase', state.plan.length + 1) + '<button type="button" class="iact structure-create-btn" data-act="add-phase" aria-label="ساخت فاز جدید" title="ساخت فاز جدید">' + I('plus') + ' ساخت فاز</button></span></div>' +
      '</section>';
  }
  function stepInsertPanel(ph, step, si) {
    const target = step ? 'بالای ' + stepNumLabel(ph, si) : 'شروع مرحله های این فاز';
    return '<section class="structure-insert step-insert-panel" data-structure-insert="step" data-phase="' + esc(ph.id) + '"' + (step ? ' data-step="' + esc(step.id) + '"' : '') + ' aria-label="ساخت فاز یا مرحله">' +
      '<div class="structure-insert-heading">' + I('plus') + '<span><b>ساخت فاز یا مرحله</b><small>' + esc(target) + ' · با محل درج، جای دقیق را تعیین کن.</small></span></div>' +
      '<div class="structure-insert-actions">' +
      '<span class="insert-action-group">' + insertPositionControl('phase', state.plan.length + 1) + '<button type="button" class="iact structure-create-btn" data-act="add-phase" data-id="' + esc(ph.id) + '" title="ساخت فاز جدید">' + I('plus') + ' فاز</button></span>' +
      '<span class="insert-action-group">' + insertPositionControl('step', ph.steps.length + 1) + '<button type="button" class="iact structure-create-btn" data-act="add-step" data-id="' + esc(ph.id) + '" title="ساخت مرحله در این فاز">' + I('plus') + ' مرحله</button></span>' +
      '</div></section>';
  }
  function subInsertPanel(step) {
    return '<div class="structure-insert sub-insert-panel" data-structure-insert="sub" data-step="' + esc(step.id) + '" aria-label="ساخت زیرمرحله یا نکته">' +
      '<div class="structure-insert-heading">' + I('plus') + '<span><b>ساخت زیرمرحله</b><small>محل درج را مشخص کن.</small></span></div>' +
      '<div class="structure-insert-actions"><span class="insert-action-group">' + insertPositionControl('sub', step.subs.length + 1) + '<button type="button" class="iact structure-create-btn" data-act="add-sub" data-id="' + esc(step.id) + '" data-after="-1" title="ساخت زیرمرحله">' + I('plus') + ' زیرمرحله</button></span>' +
      '<button type="button" class="iact structure-tip-btn" data-act="add-tip" data-id="' + esc(step.id) + '" title="افزودن نکته">' + I('bulb') + ' نکته</button></div></div>';
  }

  function notePanel"""
),
(
"""      (s.tip ? '<div class="tip"><span class="ti">' + I('bulb') + '</span><div class="tip-content md" data-field="tip" data-id="' + esc(s.id) + '" ' + ED() + '>' + renderBlockText(s.tip) + '</div></div>' : (state.ui.editing ? '<div class="tip"><span class="ti">' + I('bulb') + '</span><div class="tip-content md" data-field="tip" data-id="' + esc(s.id) + '" ' + ED() + '>نکته تجربی این مرحله را اینجا بنویس…</div></div>' : '')) +
      '<ul class="subs">' + (deferSubs ? '' : s.subs.map((x, i) => subShown(ph, s, x) ? subHTML(ph, s, x, i, si) : '').join('')) + '</ul>' +
      '<div class="acts">' +
      '<button class="iact ' + (nv ? 'note-on' : '') + '" data-act="note-toggle" data-key="' + esc(nk) + '">' + I('note') + ' یادداشت مرحله</button>' +
      (state.ui.editing ? '<span class="acts-edit">' +
      '<span class="insert-action-group">' + insertPositionControl('sub', s.subs.length + 1) + '<button class="iact" data-act="add-sub" data-id="' + esc(s.id) + '" data-after="-1">' + I('plus') + ' زیرمرحله</button></span>' +
      '<button class="iact" data-act="add-tip" data-id="' + esc(s.id) + '">' + I('bulb') + ' نکته</button>' +
      '</span>' : '') +
      '</div>' +""",
"""      (s.tip ? '<div class="tip"><span class="ti">' + I('bulb') + '</span><div class="tip-content md" data-field="tip" data-id="' + esc(s.id) + '" ' + ED() + '>' + renderBlockText(s.tip) + '</div></div>' : (state.ui.editing ? '<div class="tip"><span class="ti">' + I('bulb') + '</span><div class="tip-content md" data-field="tip" data-id="' + esc(s.id) + '" ' + ED() + '>نکته تجربی این مرحله را اینجا بنویس…</div></div>' : '')) +
      (state.ui.editing ? subInsertPanel(s) : '') +
      '<ul class="subs">' + (deferSubs ? '' : s.subs.map((x, i) => subShown(ph, s, x) ? subHTML(ph, s, x, i, si) : '').join('')) + '</ul>' +
      '<div class="acts">' +
      '<button class="iact ' + (nv ? 'note-on' : '') + '" data-act="note-toggle" data-key="' + esc(nk) + '">' + I('note') + ' یادداشت مرحله</button>' +
      '</div>' +"""
),
(
"""      (state.ui.editing ? '<div class="editbar"><b>حالت ویرایش:</b> روی متن ها کلیک کن و مستقیم تایپ کن؛ Enter = تأیید.' +
      '<span class="phase-add-actions">' +
      '<span class="insert-action-group">' + insertPositionControl('step', ph.steps.length + 1) + '<button class="iact phase-add-btn" data-act="add-step" data-id="' + esc(ph.id) + '" aria-label="افزودن مرحله به این فاز" title="افزودن مرحله به این فاز">' + I('plus') + ' افزودن مرحله</button></span>' +
      '<span class="insert-action-group">' + insertPositionControl('phase', state.plan.length + 1) + '<button class="iact phase-add-btn" data-act="add-phase" data-id="' + esc(ph.id) + '" aria-label="افزودن فاز جدید" title="افزودن فاز جدید">' + I('plus') + ' افزودن فاز</button></span>' +
      '</span>' +
      '<button class="iact" data-act="move-phase" data-id="' + esc(ph.id) + '" data-dir="-1">' + I('up') + ' فاز</button>' +
      '<button class="iact" data-act="move-phase" data-id="' + esc(ph.id) + '" data-dir="1">' + I('down') + ' فاز</button>' +
      '</div>' : '') +
      '<div class="steps">' + (deferSteps ? '' : steps.map((s, i) => stepHTML(ph, s, ph.steps.indexOf(s))).join('')) + '</div>' +""",
"""      (state.ui.editing ? '<div class="editbar"><b>حالت ویرایش:</b> روی متن ها کلیک کن و مستقیم تایپ کن؛ Enter = تأیید.' +
      '<button class="iact" data-act="move-phase" data-id="' + esc(ph.id) + '" data-dir="-1">' + I('up') + ' فاز</button>' +
      '<button class="iact" data-act="move-phase" data-id="' + esc(ph.id) + '" data-dir="1">' + I('down') + ' فاز</button>' +
      '</div>' : '') +
      '<div class="steps">' + (deferSteps ? (state.ui.editing && !ph.steps.length ? stepInsertPanel(ph, null, 0) : '') : ((state.ui.editing && !steps.length ? stepInsertPanel(ph, null, 0) : '') + steps.map((s, i) => (state.ui.editing ? stepInsertPanel(ph, s, ph.steps.indexOf(s)) : '') + stepHTML(ph, s, ph.steps.indexOf(s))).join(''))) + '</div>' +"""
),
(
"""  function renderSearchResults() {
    const main=$('#phases'); if(!main){render();return;}
    const y=window.scrollY,query=String(state.ui.q||'').trim();
    const token=++searchRenderGeneration;
    main.dataset.searchRendering='true';
    if(spyObs)spyObs.disconnect();
    main.replaceChildren();
    let i=0,visible=0;const pending=[],pendingSubs=[];
    const finish=()=>{
      if(!visible)main.innerHTML='<div class="card"><div class="empty">موردی با این فیلتر/جست وجو پیدا نشد.</div></div>';
      if(document.scrollingElement)document.scrollingElement.scrollTop=y;
      spy();updateHeaderCompact();
      attachmentStore.resolve(main);
      main.dataset.searchRendering='false';
    };""",
"""  function renderSearchResults(restoreY, focusId) {
    const main=$('#phases'); if(!main){render(focusId);return;}
    const y=Number.isFinite(restoreY)?restoreY:window.scrollY,query=String(state.ui.q||'').trim();
    const token=++searchRenderGeneration;
    main.dataset.searchRendering='true';
    if(spyObs)spyObs.disconnect();
    main.replaceChildren();
    if(state.ui.editing){const t=document.createElement('template');t.innerHTML=phaseCreatePanel();main.appendChild(t.content);}
    let i=0,visible=0;const pending=[],pendingSubs=[];
    const finish=()=>{
      if(!visible){const empty='<div class="card"><div class="empty">موردی با این فیلتر/جست وجو پیدا نشد.</div></div>';if(state.ui.editing)main.insertAdjacentHTML('beforeend',empty);else main.innerHTML=empty;}
      if(document.scrollingElement)document.scrollingElement.scrollTop=y;
      spy();updateHeaderCompact();
      attachmentStore.resolve(main);
      main.dataset.searchRendering='false';
      if(focusId)requestAnimationFrame(()=>flash(focusId));
    };"""
),
(
"""        const step=item.steps[item.index++],ix=item.ph.steps.indexOf(step),t=document.createElement('template');
        t.innerHTML=stepHTML(item.ph,step,ix,true);const article=t.content.firstElementChild,subList=article&&article.querySelector('.subs');""",
"""        const step=item.steps[item.index++],ix=item.ph.steps.indexOf(step),t=document.createElement('template');
        t.innerHTML=(state.ui.editing?stepInsertPanel(item.ph,step,ix):'')+stepHTML(item.ph,step,ix,true);const article=t.content.querySelector('.step'),subList=article&&article.querySelector('.subs');"""
),
(
"""  function render() {
    searchRenderGeneration++;
    const y = window.scrollY;""",
"""  function render(focusId) {
    searchRenderGeneration++;
    const y = window.scrollY;"""
),
(
"""    if (state.ui.editing) renderSearchResults(); else spy();
  }""",
"""    if (state.ui.editing) renderSearchResults(y, focusId); else spy();
  }"""
),
(
"""    state.open[phId] = true; touch(); render();
    flash(s.id);
    toast('مرحله جدید در جایگاه ' + fa(ph.steps.indexOf(s) + 1) + ' درج شد؛ شماره بقیه مراحل خودکار به روز شد.');""",
"""    state.open[phId] = true; touch(); render(s.id);
    toast('مرحله جدید در جایگاه ' + fa(ph.steps.indexOf(s) + 1) + ' درج شد؛ شماره بقیه مراحل خودکار به روز شد.');"""
),
(
"""    touch(); render(); flash(item.id);
    toast('زیرمرحله جدید در جایگاه ' + fa(list.indexOf(item) + 1) + ' درج شد؛ شماره بقیه خودکار به روز شد.');""",
"""    touch(); render(item.id);
    toast('زیرمرحله جدید در جایگاه ' + fa(list.indexOf(item) + 1) + ' درج شد؛ شماره بقیه خودکار به روز شد.');"""
),
(
"""    state.open[ph.id] = true;
    touch(); render(); flash(ph.id);
    toast('فاز جدید در جایگاه ' + fa(state.plan.indexOf(ph) + 1) + ' درج شد؛ شماره همه فازها خودکار به روز شد.');""",
"""    state.open[ph.id] = true;
    touch(); render(ph.id);
    toast('فاز جدید در جایگاه ' + fa(state.plan.indexOf(ph) + 1) + ' درج شد؛ شماره همه فازها خودکار به روز شد.');"""
)
]
for n,(old,new) in enumerate(ops,1):
    count=s.count(old)
    assert count==1,f'op {n}: expected 1 match, got {count}'
    s=s.replace(old,new,1)
p.write_text(s,encoding='utf-8')
print(f'Applied {len(ops)} scoped edit-creation placement, jump, and responsive-style changes.')
