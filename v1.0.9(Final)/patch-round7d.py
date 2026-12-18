from pathlib import Path
p=Path('/home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html')
s=p.read_text(encoding='utf8')
old='''  function renderKeepingViewport() {
    const y=window.scrollY;
    const token=(window.__localViewportToken||0)+1;
    window.__localViewportToken=token;
    render();
    const restore=()=>{
      if(window.__localViewportToken!==token)return;
      const main=$('#phases');
      if(!main||main.dataset.searchRendering!=='false'){requestAnimationFrame(restore);return;}
      // The edit renderer briefly replaces the long document with an empty shell. Restore y
      // after its batches settle and again across subsequent layout frames, without navigating
      // to another item or disabling the calibrated content-visibility placeholders.
      const putBack=()=>{
        if(window.__localViewportToken!==token)return;
        const scroller=document.scrollingElement;
        if(scroller)scroller.scrollTop=y;
      };
      putBack();
      [0,70,180,420].forEach(delay=>setTimeout(putBack,delay));
    };
    requestAnimationFrame(restore);
  }'''
new='''  function renderKeepingViewport(phaseId) {
    const y=window.scrollY;
    const ph=findPhase(phaseId),current=document.getElementById(phaseId);
    // Only the affected Phase needs new numbers and controls. Replacing that one card keeps
    // the document's scroll geometry intact instead of briefly rebuilding the whole long page.
    if(!state.ui.editing||!ph||!current){render();return;}
    const t=document.createElement('template');
    t.innerHTML=phaseHTML(ph,state.plan.indexOf(ph));
    const fresh=t.content.firstElementChild;
    current.replaceWith(fresh);
    refreshPhaseTrees();
    updateStats();
    spy();
    attachmentStore.resolve(fresh);
    if(document.scrollingElement)document.scrollingElement.scrollTop=y;
    requestAnimationFrame(()=>{if(document.scrollingElement)document.scrollingElement.scrollTop=y;});
  }'''
n=s.count(old);assert n==1,f'expected local renderer once, got {n}'
s=s.replace(old,new)
old2="""    f.ph.steps = f.ph.steps.filter(s => s.id !== id); touch(); renderKeepingViewport(); toast('مرحله حذف شد');"""
new2="""    f.ph.steps = f.ph.steps.filter(s => s.id !== id); touch(); renderKeepingViewport(f.ph.id); toast('مرحله حذف شد');"""
n=s.count(old2);assert n==1,f'Step invocation expected once, got {n}'
s=s.replace(old2,new2)
old3="""    f.s.subs.splice(Number(i), 1); touch(); renderKeepingViewport(); toast('زیرمرحله حذف شد');"""
new3="""    f.s.subs.splice(Number(i), 1); touch(); renderKeepingViewport(f.ph.id); toast('زیرمرحله حذف شد');"""
n=s.count(old3);assert n==1,f'Sub invocation expected once, got {n}'
s=s.replace(old3,new3)
p.write_text(s,encoding='utf8')
print('Replaced full-page deletion rerender with scoped selected-Phase rerender and exact scroll restoration.')
