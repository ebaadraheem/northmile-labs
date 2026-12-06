// Deterministic timeline: render(t) sets the whole page state for time t (seconds).
// Attributes:
//  data-in="t"            hidden before t, fades/slides in over 0.3s
//  data-out="t"           fades out from t, hidden after t+0.3
//  data-anim="slide|pop|fade|up" entrance style (default up)
//  data-type="t0:t1"      types data-text between t0 and t1 (caret while typing); data-clear="t" empties it; data-ph placeholder
//  data-swap='[[t,"html"],...]'  innerHTML switches at times
//  data-cls='[[t,"a b"],[t2,"-a"]]'  add (or remove with -) classes at times
//  data-count="t0:t1:from:to:decimals" number counts up; data-pre/data-suf
//  data-typing="t0:t1"    typing-dots bubble visible only in [t0,t1)
// window.CURSOR = [[tStart,tEnd,"#sel", clickAt?]]  arrow cursor moves to element centre
// window.TAPS   = [[t,"#sel"], [t0,"#sel",t1]] touch ripple (press) at element
(function(){
const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);
const q=s=>document.querySelector(s);
const items={};
function collect(){
  items.in=[...document.querySelectorAll('[data-in]')]; items.in.forEach(e=>e._d=e.style.display||'');
  items.out=[...document.querySelectorAll('[data-out]')];
  items.type=[...document.querySelectorAll('[data-type]')];
  items.swap=[...document.querySelectorAll('[data-swap]')].map(e=>({e,v:JSON.parse(e.dataset.swap),orig:e.innerHTML}));
  items.cls=[...document.querySelectorAll('[data-cls]')].map(e=>({e,v:JSON.parse(e.dataset.cls),orig:e.className}));
  items.count=[...document.querySelectorAll('[data-count]')];
  items.typing=[...document.querySelectorAll('[data-typing]')];
}
function center(sel){const el=q(sel); if(!el) return null; const r=el.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height*0.55];}
window.render=function(t){
  if(!items.in) collect();
  for(const {e,v,orig} of items.swap){let h=orig;for(const [tt,html] of v) if(t>=tt) h=html; if(e.innerHTML!==h) e.innerHTML=h;}
  for(const {e,v,orig} of items.cls){const set=new Set(orig.split(/\s+/).filter(Boolean));for(const [tt,c] of v) if(t>=tt) for(const k of c.split(/\s+/)){ if(k.startsWith('-')) set.delete(k.slice(1)); else set.add(k);} e.className=[...set].join(' ');}
  for(const e of items.typing){const [a,b]=e.dataset.typing.split(':').map(Number); e.style.display=(t>=a&&t<b)?'':'none'; if(t>=a&&t<b){const ph=Math.floor((t*6)%3); [...e.children].forEach((c,i)=>c.style.opacity=ph===i?1:.35);} }
  for(const e of items.in){
    const a=+e.dataset.in, anim=e.dataset.anim||'up';
    if(t<a){e.style.display='none';continue}
    e.style.display=e._d;
    const p=ease((t-a)/(anim==='slide'?0.45:0.3));
    e.style.opacity = anim==='slide'?1:p;
    e.style.transform = anim==='slide'?`translateX(${(1-p)*100}%)`: anim==='pop'?`scale(${0.94+0.06*p})`: anim==='fade'?'':`translateY(${(1-p)*8}px)`;
  }
  for(const e of items.out){
    const a=+e.dataset.out;
    if(t>=a+0.3){e.style.display='none';continue}
    if(t>=a){const p=ease((t-a)/0.3); e.style.opacity=1-p; if(e.dataset.anim==='slide') e.style.transform=`translateX(${-p*30}%)`;}
  }
  for(const e of items.type){
    const [a,b]=e.dataset.type.split(':').map(Number), txt=e.dataset.text, clear=e.dataset.clear?+e.dataset.clear:Infinity, ph=e.dataset.ph||'';
    let html;
    if(t<a||t>=clear) html=`<span class="ph">${ph}</span>`;
    else if(t<b){const n=Math.floor(txt.length*(t-a)/(b-a)); html=txt.slice(0,n).replace(/&/g,'&amp;')+'<span class="caret"></span>';}
    else html=txt.replace(/&/g,'&amp;');
    if(e.innerHTML!==html) e.innerHTML=html;
  }
  for(const e of items.count){
    const [a,b,f,to,dec]=e.dataset.count.split(':').map(Number); const p=t<a?0:t>=b?1:ease((t-a)/(b-a));
    const v=f+(to-f)*p; e.textContent=(e.dataset.pre||'')+v.toLocaleString('en-US',{minimumFractionDigits:dec||0,maximumFractionDigits:dec||0})+(e.dataset.suf||'');
  }
  // cursor: moves are chained; each starts where the previous ended
  const cur=q('#cursor');
  if(cur && window.CURSOR){
    let prev=[1500,950], show=false, pos=null, press=false;
    for(const [a,b,sel,click] of window.CURSOR){
      if(t<a) break;
      const c=center(sel); if(!c) continue;
      const p=ease((t-a)/Math.max(.01,b-a));
      pos=[prev[0]+(c[0]-prev[0])*p, prev[1]+(c[1]-prev[1])*p];
      show = t < (click||b)+0.8;
      press = !!click && t>=click && t<click+0.15;
      prev=c;
    }
    if(show&&pos){cur.style.left=pos[0]+'px';cur.style.top=pos[1]+'px';cur.style.transform=`scale(${press?0.85:1})`;}
    else cur.style.left='-60px';
  }
  const tap=q('#tapdot');
  if(tap && window.TAPS){
    tap.style.display='none';
    for(const tp of window.TAPS){
      const [a,sel,b]=tp; const end=b??a+0.18;
      if(t>=a-0.12 && t<end){const c=center(sel); if(!c) continue; tap.style.display='block'; tap.style.left=c[0]+'px'; tap.style.top=c[1]+'px'; tap.style.transform=`translate(-50%,-50%) scale(${t<a?0.8:1.1})`; break;}
    }
  }
};
document.addEventListener('DOMContentLoaded',()=>{if(!items.in) collect(); render(window.STILL??0);});
})();
