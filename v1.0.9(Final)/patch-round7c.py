from pathlib import Path
p=Path('/home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html')
s=p.read_text(encoding='utf8')
old='''  function renderKeepingViewport() {
    const y=window.scrollY;
    const root=document.documentElement;
    const token=(window.__localViewportToken||0)+1;
    window.__localViewportToken=token;
    // Actual phase heights are needed before restoring y; otherwise content-visibility placeholders
    // can make a deletion look like an unrelated navigation.
    root.classList.add('nav-stable');
    render();
    const restore=()=>{
      if(window.__localViewportToken!==token)return;
      const main=$('#phases');
      if(!main||main.dataset.searchRendering!=='false'){requestAnimationFrame(restore);return;}
      const scroller=document.scrollingElement;
      if(scroller)scroller.scrollTop=y;
      requestAnimationFrame(()=>{
        if(window.__localViewportToken!==token)return;
        if(document.scrollingElement)document.scrollingElement.scrollTop=y;
        requestAnimationFrame(()=>{
          if(window.__localViewportToken!==token)return;
          if(document.scrollingElement)document.scrollingElement.scrollTop=y;
          setTimeout(()=>{if(window.__localViewportToken===token)root.classList.remove('nav-stable');},180);
        });
      });
    };
    requestAnimationFrame(restore);
  }'''
new='''  function renderKeepingViewport() {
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
n=s.count(old);assert n==1,f'expected one local viewport renderer, found {n}'
s=s.replace(old,new)
p.write_text(s,encoding='utf8')
print('Replaced local deletion viewport restoration with post-batch stable y restoration.')
