from pathlib import Path
p=Path('/home/user/uploads/packpolymer-marketplace-roadmap-v1.0.3.html')
s=p.read_text(encoding='utf-8')
ops=[]
def op(old,new,label,count=1):
 global s
 n=s.count(old); assert n==count,f'{label}: expected {count}, found {n}'
 s=s.replace(old,new,count);ops.append(label)

old="""      const panel=document.createElement('section');panel.className='inline-confirm';panel.setAttribute('role','group');
      panel.innerHTML='<div class=\"inline-confirm-message\">'+esc(String(message||'')).replace(/\\n/g,'<br>')+'</div><div class=\"inline-confirm-actions\"><button type=\"button\" class=\"btn\" data-confirm-no>لغو</button><button type=\"button\" class=\"btn pri\" data-confirm-yes>'+(yesLabel||'تایید')+'</button></div>';
      const top=$('.topbar'),host=hostOverride&&hostOverride.isConnected?hostOverride:(top&&top.parentElement?top.parentElement:$('#app'));
      if(hostOverride&&hostOverride.isConnected){const anchor=hostOverride.classList.contains('nb')?$('.nb-head',hostOverride):null;if(anchor)anchor.insertAdjacentElement('afterend',panel);else host.prepend(panel);}
      else if(top&&top.parentElement)top.insertAdjacentElement('afterend',panel);else if(host)host.prepend(panel);else document.body.appendChild(panel);"""
new="""      const panel=document.createElement('section');panel.className='inline-confirm';panel.setAttribute('role','group');
      panel.innerHTML='<div class=\"inline-confirm-message\">'+esc(String(message||'')).replace(/\\n/g,'<br>')+'</div><div class=\"inline-confirm-actions\"><button type=\"button\" class=\"btn\" data-confirm-no>لغو</button><button type=\"button\" class=\"btn pri\" data-confirm-yes>'+(yesLabel||'تایید')+'</button></div>';
      const localHost=hostOverride&&hostOverride.host?hostOverride.host:hostOverride;
      const localAfter=hostOverride&&hostOverride.host?hostOverride.after:null;
      const hasLocalHost=!!(localHost&&localHost.isConnected);
      const top=$('.topbar'),host=hasLocalHost?localHost:(top&&top.parentElement?top.parentElement:$('#app'));
      if(hasLocalHost){const anchor=localHost.classList.contains('nb')?$('.nb-head',localHost):null;if(localAfter&&localAfter.parentElement===localHost)localAfter.insertAdjacentElement('afterend',panel);else if(anchor)anchor.insertAdjacentElement('afterend',panel);else host.prepend(panel);}
      else if(top&&top.parentElement)top.insertAdjacentElement('afterend',panel);else if(host)host.prepend(panel);else document.body.appendChild(panel);"""
op(old,new,'allow a local confirmation to be placed after a local anchor')
op("""      requestAnimationFrame(()=>{const r=panel.getBoundingClientRect();if(!hostOverride&&(r.top<0||r.bottom>innerHeight))panel.scrollIntoView({block:'center',behavior:'smooth'});const cancel=panel.querySelector('[data-confirm-no]');""","""      requestAnimationFrame(()=>{const r=panel.getBoundingClientRect();if(!hasLocalHost&&(r.top<0||r.bottom>innerHeight))panel.scrollIntoView({block:'center',behavior:'smooth'});const cancel=panel.querySelector('[data-confirm-no]');""",'keep all locally anchored confirmations from scrolling')
op("""    const stepHost=document.getElementById(id);
    if (!await showInlineConfirm('این مرحله حذف شود؟','حذف مرحله',stepHost)) return;""","""    const stepHost=document.getElementById(id);
    const stepHead=stepHost&&stepHost.querySelector(':scope > .st-head');
    if (!await showInlineConfirm('این مرحله حذف شود؟','حذف مرحله',{host:stepHost,after:stepHead})) return;""",'place Step confirmation directly below selected Step header')
p.write_text(s,encoding='utf8')
print('Applied',len(ops),'scoped local Step-confirmation placement changes:')
for x in ops:print('-',x)
