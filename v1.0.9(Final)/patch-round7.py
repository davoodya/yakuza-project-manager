from pathlib import Path
import re

p=Path('/home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html')
s=p.read_text(encoding='utf-8')
changes=[]
def op(old,new,label,count=1):
    global s
    n=s.count(old)
    assert n==count, f'{label}: expected {count}, found {n}'
    s=s.replace(old,new,count); changes.append(label)

# The existing inline confirmation is already responsive; this confines a Step confirmation to its own card.
op('''.step:hover{border-color:var(--line-strong)}\n.step.done{background:rgba(20,40,44,.42);border-color:rgba(52,211,153,.24)}''','''.step:hover{border-color:var(--line-strong)}\n/* Destructive Step confirmation stays visually and spatially inside the selected Step. */\n.step>.inline-confirm{max-width:none;margin:9px 9px 0;border-color:rgba(251,191,36,.45);border-radius:11px}\n.step.done{background:rgba(20,40,44,.42);border-color:rgba(52,211,153,.24)}''','scope Step confirmation styling to selected Step')

# Preserve the local viewport through the async edit-mode renderer; this is used only by Step/Sub Step deletion.
anchor='''  async function delPhase(id) {'''
insert='''  function renderKeepingViewport() {\n    const y=window.scrollY;\n    const root=document.documentElement;\n    const token=(window.__localViewportToken||0)+1;\n    window.__localViewportToken=token;\n    // Actual phase heights are needed before restoring y; otherwise content-visibility placeholders\n    // can make a deletion look like an unrelated navigation.\n    root.classList.add('nav-stable');\n    render();\n    const restore=()=>{\n      if(window.__localViewportToken!==token)return;\n      const main=$('#phases');\n      if(!main||main.dataset.searchRendering!=='false'){requestAnimationFrame(restore);return;}\n      const scroller=document.scrollingElement;\n      if(scroller)scroller.scrollTop=y;\n      requestAnimationFrame(()=>{\n        if(window.__localViewportToken!==token)return;\n        if(document.scrollingElement)document.scrollingElement.scrollTop=y;\n        requestAnimationFrame(()=>{\n          if(window.__localViewportToken!==token)return;\n          if(document.scrollingElement)document.scrollingElement.scrollTop=y;\n          setTimeout(()=>{if(window.__localViewportToken===token)root.classList.remove('nav-stable');},180);\n        });\n      });\n    };\n    requestAnimationFrame(restore);\n  }\n\n  async function delPhase(id) {'''
op(anchor,insert,'add stable local-viewport renderer for local deletions')

# Anchor the Step confirmation within the clicked card. Cancelling does not render, and therefore cannot move the page.
op('''  async function delStep(id) {\n    const f = findStep(id); if (!f) return;\n    if (!await showInlineConfirm('این مرحله حذف شود؟','حذف مرحله')) return;\n    f.ph.steps = f.ph.steps.filter(s => s.id !== id); touch(); render(); toast('مرحله حذف شد');\n  }\n  function delSub(stepId, i) {\n    const f = findStep(stepId); if (!f) return;\n    f.s.subs.splice(Number(i), 1); touch(); render(); toast('زیرمرحله حذف شد');\n  }''','''  async function delStep(id) {\n    const f = findStep(id); if (!f) return;\n    const stepHost=document.getElementById(id);\n    if (!await showInlineConfirm('این مرحله حذف شود؟','حذف مرحله',stepHost)) return;\n    f.ph.steps = f.ph.steps.filter(s => s.id !== id); touch(); renderKeepingViewport(); toast('مرحله حذف شد');\n  }\n  function delSub(stepId, i) {\n    const f = findStep(stepId); if (!f) return;\n    f.s.subs.splice(Number(i), 1); touch(); renderKeepingViewport(); toast('زیرمرحله حذف شد');\n  }''','anchor Step confirmation locally and preserve viewport after Step/Sub deletion')

# The generic mobile confirmation rule exists already. Tighten only its selected-Step spacing for touch-size screens.
op('''  .inline-confirm{align-items:stretch;flex-direction:column;margin:8px 10px;padding:10px}\n  .inline-confirm-actions{justify-content:flex-end}''','''  .inline-confirm{align-items:stretch;flex-direction:column;margin:8px 10px;padding:10px}\n  .step>.inline-confirm{margin:7px 7px 0;padding:9px}\n  .inline-confirm-actions{justify-content:flex-end}''','add responsive Step confirmation spacing')

p.write_text(s,encoding='utf-8')
print('Applied',len(changes),'scoped Step/Sub deletion fixes:')
for c in changes: print('-',c)
