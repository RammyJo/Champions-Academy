document.documentElement.classList.add("js");

const menu = document.querySelector("#menu");
const nav = document.querySelector("#primary");
const groups = [...nav.querySelectorAll("details")];
const mobile = matchMedia("(max-width: 940px)");

function setMenu(open) {
  menu.setAttribute("aria-expanded", String(open));
  nav.classList.toggle("open", open);
  document.querySelector(".header").classList.toggle("menu-expanded", open);
  document.documentElement.classList.toggle("menu-open", open);
  document.querySelector("main").inert=open;
  document.querySelector("footer").inert=open;
  menu.querySelector(".menu-label").textContent = open ? "Close" : "Explore";
  if (!open) groups.forEach(resetGroup);
}

menu.addEventListener("click", () => setMenu(!nav.classList.contains("open")));
mobile.addEventListener("change", () => setMenu(false));

// Animate the actual accordion height, so following sections flow naturally.
const accordionMotion = matchMedia("(prefers-reduced-motion: no-preference)");
const accordionState = new WeakMap();
function resetGroup(group) {
  const state = accordionState.get(group);
  if (state?.animation) state.animation.cancel();
  accordionState.delete(group);
  group.open = false;
  group.style.height = "";
  group.style.overflow = "";
  group.removeAttribute("data-closing");
}
function groupIsOpening(group) {
  return accordionState.get(group)?.target ?? group.open;
}
function animateGroup(group, open) {
  if (groupIsOpening(group) === open) return;
  const summary = group.querySelector("summary");
  const start = group.getBoundingClientRect().height;
  const state = accordionState.get(group);
  if (state?.animation) state.animation.cancel();
  if (!accordionMotion.matches || !nav.classList.contains("open") || !group.animate) {
    resetGroup(group);
    group.open = open;
    return;
  }
  group.open = true;
  group.style.overflow = "hidden";
  group.style.height = "auto";
  const end = open ? group.getBoundingClientRect().height : summary.getBoundingClientRect().height;
  group.style.height = start + "px";
  group.toggleAttribute("data-closing", !open);
  const next = { target: open, animation: null };
  accordionState.set(group, next);
  const animation = group.animate([{ height: start + "px" }, { height: end + "px" }], {
    duration: open ? 460 : 380,
    easing: "cubic-bezier(.22,1,.36,1)",
    fill: "both"
  });
  next.animation = animation;
  animation.onfinish = () => {
    if (accordionState.get(group) !== next) return;
    if (!open) group.open = false;
    group.style.height = "";
    group.style.overflow = "";
    group.removeAttribute("data-closing");
    accordionState.delete(group);
    animation.cancel();
  };
}
groups.forEach(group => {
  group.querySelector("summary").addEventListener("click", event => {
    event.preventDefault();
    const open = !groupIsOpening(group);
    if (open) groups.filter(other => other !== group).forEach(other => animateGroup(other, false));
    animateGroup(group, open);
  });
});
accordionMotion.addEventListener("change", () => {
  if (accordionMotion.matches) return;
  groups.forEach(group => { const open = groupIsOpening(group); resetGroup(group); group.open = open; });
});

document.addEventListener("click", event => {
  if (!nav.contains(event.target) && !menu.contains(event.target)) setMenu(false);
});

document.addEventListener("keydown", event => {
  if (event.key !== "Escape") return;
  const group = groups.find(item => groupIsOpening(item));
  if (group) {
    animateGroup(group, false);
    group.querySelector("summary").focus();
  } else if (nav.classList.contains("open")) {
    setMenu(false);
    menu.focus();
  }
});

const hero = document.querySelector('.hero');
const motion = matchMedia('(prefers-reduced-motion: no-preference)');


// Match the Community website's native cross-document transition, without the old delayed curtain.
const ease = 'cubic-bezier(.18,.75,.22,1)';
const transitionRoot=document.documentElement;
addEventListener('pagereveal',e=>{if(e.viewTransition){transitionRoot.dataset.ccNavTransition='native-running';e.viewTransition.finished.then(()=>transitionRoot.dataset.ccNavTransition='native-complete',()=>transitionRoot.dataset.ccNavTransition='native-skipped');}});
if(!('onpagereveal' in window)&&motion.matches){try{if(document.referrer&&new URL(document.referrer).origin===location.origin){transitionRoot.classList.add('cc109-fallback');transitionRoot.dataset.ccNavTransition='fallback'}}catch{}}
let scrollFrame=0;
function updateProgress(){
  scrollFrame=0;
  document.documentElement.style.setProperty('--read-progress',motion.matches ? Math.min(1,Math.max(0,scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))) : 0);
}
addEventListener('scroll',()=>{if(!scrollFrame)scrollFrame=requestAnimationFrame(updateProgress)}, {passive:true});
addEventListener('resize',updateProgress);
updateProgress();

const filters = document.querySelector(".gallery-filters");
const cards = [...document.querySelectorAll(".all-moments .moment-card")];
if (filters) {
  const count = document.querySelector(".gallery-count");
  function filterPhotos(category) {
    filters.querySelectorAll("button").forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.filter === category));
    });
    const positions = new Map(cards.filter(c => !c.hidden).map(c => [c,c.getBoundingClientRect()]));
    cards.forEach(card => { card.hidden = category !== "All moments" && card.dataset.category !== category; });
    if (motion.matches) cards.filter(c => !c.hidden).forEach(card => {
      const before = positions.get(card), after = card.getBoundingClientRect();
      card.animate([{translate:before ? (before.left-after.left)+'px '+(before.top-after.top)+'px' : '0 6px'}, {translate:'0 0'}], {duration:300,easing:'cubic-bezier(.18,.75,.22,1)'});
    });
    const shown = cards.filter(card => !card.hidden).length;
    count.textContent = `${shown} ${shown === 1 ? "moment" : "moments"}${category === "All moments" ? " from our community" : ` · ${category}`}`;
  }
  filters.querySelectorAll("button").forEach(button => button.addEventListener("click", () => filterPhotos(button.dataset.filter)));
  filters.hidden = false;
  filterPhotos("All moments");
}

// Keep only the school level between admissions pages. No learner details are stored here.
const levels = ['preschool', 'grade-school', 'junior-high-school'];
const selectedLevel = document.querySelector('#school-level');
const queryLevel = new URLSearchParams(location.search).get('level');
let savedLevel = '';
try { savedLevel = sessionStorage.getItem('champions-level') || ''; } catch {}
function useLevel(level, animateChange=false) {
  const guidance=document.getElementById('level-guidance');
  const before=guidance?guidance.getBoundingClientRect().height:0;
  const valid = levels.includes(level) ? level : '';
  try { if (valid) sessionStorage.setItem('champions-level', valid); else sessionStorage.removeItem('champions-level'); } catch {}
  document.querySelectorAll('[data-level]').forEach(item => { item.hidden = item.dataset.level !== valid; });
  if(animateChange&&guidance)caRevealLevel(guidance,before,guidance.querySelector('[data-level]:not([hidden])'));
  document.querySelectorAll('a[href^="/requirements/"], a[href^="/pre-register/"], a[href^="/enrollment/"]').forEach(link => {
    const url = new URL(link.href); if (valid) url.searchParams.set('level', valid); else url.searchParams.delete('level');
    link.href = url.pathname + url.search;
  });
  return valid;
}
if (selectedLevel) {
  selectedLevel.value = useLevel(levels.includes(queryLevel) ? queryLevel : savedLevel);
  selectedLevel.addEventListener('change', () => useLevel(selectedLevel.value,true));
} else if (levels.includes(queryLevel)) useLevel(queryLevel);
const enrollmentFrame = document.getElementById('caEnrollFrame');
if (enrollmentFrame) addEventListener('message', event => {
  if (event.source !== enrollmentFrame.contentWindow || !/^https:\/\/([a-z0-9-]+\.)?(script\.google\.com|googleusercontent\.com)$/.test(event.origin)) return;
  const height = Number(event.data?.height);
  if (event.data?.type === 'ca-enroll-resize' && Number.isFinite(height) && height >= 400 && height < 12000) enrollmentFrame.style.height = (height + 24) + 'px';
});
addEventListener('scroll', () => document.querySelector('.header')?.classList.toggle('scrolled', scrollY > 15), {passive:true});
// Browse three school-life scenes with the same short directional motion as the gallery.
document.querySelectorAll('.life-browser').forEach(browser=>{
  const tabs=[...browser.querySelectorAll('[role=tab]')], panels=[...browser.querySelectorAll('[role=tabpanel]')];
  const list=browser.querySelector('[role=tablist]'),status=browser.querySelector('.life-status');
  let active=0,ticket=0;
  async function select(index){
    const request=++ticket;if(index===active){browser.setAttribute('aria-busy','false');status.textContent='';return;}
    const img=panels[index].querySelector('img');img.loading='eager';browser.setAttribute('aria-busy','true');
    try{await img.decode()}catch{if(request===ticket){browser.setAttribute('aria-busy','false');status.textContent='This photo could not load. Please try again.'}return}
    if(request!==ticket)return;
    panels[active].hidden=true;panels[index].hidden=false;
    tabs.forEach((tab,i)=>{tab.setAttribute('aria-selected',String(i===index));tab.tabIndex=i===index?0:-1});
    if(motion.matches)panels[index].animate([{translate:(index>active?25:-25)+'px 0',opacity:0,clipPath:'inset(0 12% 0 0)'},{translate:'0 0',opacity:1,clipPath:'inset(0 0 0 0)'}],{duration:560,easing:ease});
    active=index;status.textContent='';browser.setAttribute('aria-busy','false');
  }
  tabs.forEach((tab,index)=>{
    tab.addEventListener('click',()=>select(index));
    tab.addEventListener('keydown',event=>{
      let next=index;
      if(['ArrowRight','ArrowDown'].includes(event.key))next=(index+1)%tabs.length;
      else if(['ArrowLeft','ArrowUp'].includes(event.key))next=(index+tabs.length-1)%tabs.length;
      else if(event.key==='Home')next=0;else if(event.key==='End')next=tabs.length-1;else return;
      event.preventDefault();tabs[next].focus();select(next);
    });
  });
  list.hidden=false;
});

// Real campus film and gently crossfading scenes. The film has no audio track.
document.querySelectorAll('[data-front-carousel]').forEach(carousel => {
  const slides=[...carousel.querySelectorAll('.front-slide')];
  const previous=carousel.querySelector('[data-front-prev]');
  const next=carousel.querySelector('[data-front-next]');
  const toggle=carousel.querySelector('[data-front-toggle]');
  const counter=carousel.querySelector('[data-front-count]');
  const timerBar=carousel.querySelector('.reel-timer');
  const controls=carousel.querySelector('.front-controls');
  const film=carousel.querySelector('.hero-film');
  let index=0,timer,active=true,paused=!motion.matches||Boolean(navigator.connection?.saveData),ticket=0;
  function duration(){return index===0&&film&&!film.error?12000:7200}
  function stop(){clearTimeout(timer);timerBar.classList.remove('is-running');film?.pause();}
  function filmState(){
    if(!film)return;
    if(index!==0||paused||!active||document.hidden||!motion.matches){film.pause();return}
    if(!film.src){film.src=film.dataset.film;film.addEventListener('playing',()=>film.classList.add('is-playing'));film.addEventListener('error',()=>film.classList.remove('is-playing')); }
    film.play().catch(()=>film.classList.remove('is-playing'));
  }
  function update(n){
    index=(n+slides.length)%slides.length;
    slides.forEach((slide,i)=>{slide.setAttribute('aria-hidden',String(i!==index));slide.inert=i!==index});
    counter.textContent=String(index+1).padStart(2,'0')+' / '+String(slides.length).padStart(2,'0');
    const img=slides[(index+1)%slides.length].querySelector('img');img.loading='eager';img.decode().catch(()=>{});
  }
  function schedule(){
    stop();toggle.textContent=paused?'Play':'Pause';
    toggle.setAttribute('aria-label',paused?'Play front-page photos':'Pause front-page photos');
    if(!paused&&active&&!document.hidden){
      filmState();
      timerBar.style.setProperty('--reel-duration',duration()+'ms');
      void timerBar.offsetWidth;timerBar.classList.add('is-running');
      timer=setTimeout(()=>show(index+1),duration());
    }
  }
  async function show(n){
    const request=++ticket;stop();n=(n+slides.length)%slides.length;
    const img=slides[n].querySelector('img');img.loading='eager';try{await img.decode()}catch{}
    if(request!==ticket)return;
    update(n);schedule();
  }
  previous.addEventListener('click',()=>show(index-1));next.addEventListener('click',()=>show(index+1));
  toggle.addEventListener('click',()=>{paused=!paused;schedule()});
  carousel.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();show(index+(e.key==='ArrowRight'?1:-1))}});
  document.addEventListener('visibilitychange',schedule);
  motion.addEventListener('change',()=>{if(!motion.matches)paused=true;schedule()});
  if('IntersectionObserver'in window)new IntersectionObserver(([entry])=>{active=entry.isIntersecting;schedule()},{threshold:.15}).observe(carousel);
  update(0);controls.hidden=false;schedule();
});

// Keep menu panels and in-page targets clear of the actual sticky header height.
const measuredHeader = document.querySelector('.header');
if (measuredHeader && 'ResizeObserver' in window) {
  new ResizeObserver(() => {
    document.documentElement.style.setProperty('--header-height', Math.ceil(measuredHeader.getBoundingClientRect().height)+'px');
  }).observe(measuredHeader);
}

const searchDialog=document.querySelector('#site-search');
const searchTrigger=document.querySelector('#search-trigger');
const searchInput=document.querySelector('#site-query');
let searchEntries=[];
let searchLoaded=false;
function drawSearch(){
  const query=searchInput.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const results=searchEntries.filter(p=>query.every(q=>(p.title+' '+p.summary+' '+p.url).toLowerCase().includes(q)));
  const list=searchDialog.querySelector('.search-results');
  list.replaceChildren();
  searchDialog.querySelector('.search-status').textContent=query.length?(results.length+' results'):'Popular pages';
  results.slice(0,query.length?20:7).forEach(p=>{
    const li=document.createElement('li'),a=document.createElement('a'),small=document.createElement('small');
    a.href=p.url;a.textContent=p.title;small.textContent=p.summary;a.append(small);li.append(a);list.append(li);
  });
}
searchTrigger?.addEventListener('click',async()=>{
  searchDialog.showModal();searchInput.focus();
  if(!searchLoaded){try{const response=await fetch('/search-index.json');searchEntries=await response.json();searchLoaded=true;}catch{searchDialog.querySelector('.search-status').textContent='Search is temporarily unavailable.';return}}
  drawSearch();
});
searchInput?.addEventListener('input',drawSearch);
searchDialog?.querySelector('[data-close-search]').addEventListener('click',()=>searchDialog.close());
searchDialog?.addEventListener('click',e=>{if(e.target===searchDialog)searchDialog.close()});
searchDialog?.addEventListener('close',()=>searchTrigger.focus());

const galleryCards=[...document.querySelectorAll('.all-moments .moment-card')];
if(galleryCards.length){
  const dialog=document.createElement('dialog');dialog.className='gallery-dialog';dialog.setAttribute('aria-label','School photo viewer');
  dialog.innerHTML='<img alt=""><div class="gallery-toolbar"><p></p><div><button type="button" data-prev aria-label="Previous photo">←</button><button type="button" data-next aria-label="Next photo">→</button><button type="button" data-close aria-label="Close photo">×</button></div></div>';
  document.body.append(dialog);let current=0,opener;
  const visible=()=>galleryCards.filter(card=>!card.hidden);
  function show(index){const cards=visible();current=(index+cards.length)%cards.length;const img=cards[current].querySelector('img'),big=dialog.querySelector('img');big.src=img.src;big.alt=img.alt;dialog.querySelector('p').textContent=(current+1)+' / '+cards.length+' · '+img.alt;}
  galleryCards.forEach(card=>{const frame=card.querySelector('.school-photo'),img=frame.querySelector('img');const b=document.createElement('button');b.className='gallery-open';b.type='button';b.setAttribute('aria-label','View photo: '+img.alt);while(frame.firstChild)b.append(frame.firstChild);frame.append(b);b.addEventListener('click',()=>{opener=b;show(visible().indexOf(card));dialog.showModal();dialog.querySelector('[data-close]').focus()})});
  dialog.querySelector('[data-prev]').addEventListener('click',()=>show(current-1));dialog.querySelector('[data-next]').addEventListener('click',()=>show(current+1));dialog.querySelector('[data-close]').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();show(current+(e.key==='ArrowRight'?1:-1))}});
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});dialog.addEventListener('close',()=>opener?.focus());
}

// Scroll choreography: editorial reveals, picture parallax, progress and staggered cards.
function setupChoreography(){
  if(!motion.matches || !('IntersectionObserver' in window))return;
  const nodes=[...document.querySelectorAll('.section-intro,.story-copy,.story-collage,.formation>div:first-child,.faith-detail,.program-card,.glance-item,.life-tabs,.life-panels,.invite .wrap,.pagehead-layout figure,.pagehead:not(.uncropped-heading) .wrap,.staff-team,.staff-list article,.browse-card,.area-list article,.timeline li,.values-grid article,.reading,.steps li,.moment-card,.notice,.directory>div')];
  const media=new Set(document.querySelectorAll('.story-collage,.faith-detail,.glance-item,.life-panels,.pagehead-layout figure,.moment-card'));
  const observer=new IntersectionObserver(entries=>{
    entries.filter(e=>e.isIntersecting).forEach(({target})=>{
      observer.unobserve(target);target.dataset.reveal='shown';
    });
  },{threshold:.12,rootMargin:'0px 0px -35px 0px'});
  nodes.forEach((node,i)=>{
    // Already visible content remains visible; motion enters as readers scroll.
    const rect=node.getBoundingClientRect();
    if(rect.top<innerHeight*.82&&rect.bottom>0)return;
    node.dataset.reveal='waiting';
    if(media.has(node))node.classList.add('media-reveal');
    const siblingIndex=Array.from(node.parentElement.children).indexOf(node);
    node.style.setProperty('--reveal-delay', Math.min(siblingIndex%4*65,195)+'ms');
    observer.observe(node);
  });
  document.documentElement.classList.add('motion-ready');
  motion.addEventListener('change',()=>{if(!motion.matches){observer.disconnect();nodes.forEach(n=>{n.dataset.reveal='shown'});document.documentElement.classList.remove('motion-ready')}});
}
setupChoreography();
let cinematicFrame=0;
function cinematicScroll(){
  cinematicFrame=0;
  if(!motion.matches){document.documentElement.style.setProperty('--hero-scroll','0');return}
  const homeHero=document.querySelector('.route-home .hero');
  if(homeHero)document.documentElement.style.setProperty('--hero-scroll',String(Math.min(Math.max(0,scrollY),homeHero.offsetHeight)));
  const collage=document.querySelector('.story-collage');
  if(collage){
    const box=collage.getBoundingClientRect();
    if(box.bottom>0&&box.top<innerHeight)collage.style.setProperty('--photo-shift',String(Math.max(-24,Math.min(24,(box.top-innerHeight*.42)*.11))));
  }
}
function queueCinematic(){if(!cinematicFrame)cinematicFrame=requestAnimationFrame(cinematicScroll)}
addEventListener('scroll',queueCinematic,{passive:true});addEventListener('resize',queueCinematic);motion.addEventListener('change',queueCinematic);queueCinematic();
// Refocus the menu after closing a section and close the panel when navigation begins.
nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>setMenu(false)));
addEventListener('pageshow',()=>setMenu(false));

const identityPause=document.querySelector('.identity-pause');
identityPause?.addEventListener('click',()=>{
  const band=identityPause.closest('.identity-band');
  const paused=band.classList.toggle('identity-paused');
  identityPause.textContent=paused?'Play':'Pause';
  identityPause.setAttribute('aria-label',paused?'Play moving school values':'Pause moving school values');
});

// V2.3 — map vertical scroll to a layered, sticky photographic story.
// Use one animation-frame update for every moving scene; keep mobile and reduced motion static.
const parallaxScene=document.querySelector('.parallax-hero');
const beltScene=document.querySelector('.belt-scene');
const campusScene=document.querySelector('.campus-scene');
const diagonalScene=document.querySelector('.diagonal-scene');
const desktopChoreography=matchMedia('(min-width:701px)');
const clamp=(v,lo=0,hi=1)=>Math.max(lo,Math.min(hi,v));
const smooth=(a,b,t)=>{const x=clamp((t-a)/(b-a));return x*x*(3-2*x)};
function sceneProgress(section){
  if(!section)return 0;
  const stage=section.firstElementChild;
  return clamp(-section.getBoundingClientRect().top/Math.max(1,section.offsetHeight-stage.offsetHeight));
}
function setVars(node,vars){for(const [key,value] of Object.entries(vars))node.style.setProperty(key,String(value))}
let storyFrame=0, beltProgress=null, beltLast=0;
function updateStoryScenes(now=performance.now()){
  storyFrame=0;
  const dynamic=desktopChoreography.matches&&motion.matches;
  const vh=innerHeight,vw=innerWidth;
  if(parallaxScene){
    const progress=dynamic?sceneProgress(parallaxScene):0;
    const titleOut=smooth(.25,.86,progress),introIn=smooth(.08,.65,progress);
    const frontVisibility=smooth(.08,.31,progress);
    setVars(parallaxScene,{
      '--scene-progress':progress,
      '--scene-image-y':(-progress*vh*.13)+'px',
      '--scene-scale':1+progress*.16,
      '--scene-title-y':(progress*vh*.42)+'px',
      '--scene-title-opacity':1-titleOut*.90,
      '--scene-front-opacity':frontVisibility,
      '--scene-intro-y':((1-introIn)*vh*.67-progress*vh*.035)+'px',
      '--scene-intro-opacity':dynamic?introIn:1,
    });
    const intro=parallaxScene.querySelector('.parallax-intro');
    intro.dataset.visible=String(!dynamic||introIn>.09);
    const titleLink=parallaxScene.querySelector('.parallax-primary');
    titleLink.tabIndex=dynamic&&titleOut>.85?-1:0;
  }
  if(beltScene){
    const target=dynamic?sceneProgress(beltScene):0;
    const track=beltScene.querySelector('.belt-track');
    const max=Math.max(0,track.scrollWidth-vw);
    const bounds=beltScene.getBoundingClientRect();
    if(!dynamic||beltProgress===null||bounds.bottom<0||bounds.top>vh){beltProgress=target;}
    else{const dt=Math.min(50,Math.max(8,now-(beltLast||now-16)));beltProgress+=(target-beltProgress)*(1-Math.exp(-dt/155));if(Math.abs(target-beltProgress)<.0002)beltProgress=target;else queueStoryUpdate();}
    beltLast=now;
    setVars(beltScene,{'--belt-x':(-max*beltProgress).toFixed(2)+'px','--belt-card-y':'0px'});
  }
  if(campusScene){
    const p=dynamic?sceneProgress(campusScene):0;
    setVars(campusScene,{'--campus-y':(-p*vh*.08)+'px','--campus-heading-y':(-p*vh*.10)+'px'});
  }
  if(diagonalScene){
    const p=dynamic?sceneProgress(diagonalScene):0;
    const canvas=diagonalScene.querySelector('.school-canvas');
    const x=Math.max(0,canvas.offsetWidth-vw),y=Math.max(0,canvas.offsetHeight-vh);
    setVars(diagonalScene,{'--canvas-x':(-x*p)+'px','--canvas-y':(-y*p)+'px','--canvas-progress':p});
  }
}
function queueStoryUpdate(){if(!storyFrame)storyFrame=requestAnimationFrame(updateStoryScenes)}
addEventListener('scroll',queueStoryUpdate,{passive:true});
addEventListener('resize',queueStoryUpdate);
desktopChoreography.addEventListener('change',queueStoryUpdate);
motion.addEventListener('change',queueStoryUpdate);
addEventListener('load',queueStoryUpdate);
queueStoryUpdate();

// School highlights are story hotspots, not fictitious physical room locations.
document.querySelectorAll('[data-campus]').forEach(button=>{
  const dialog=document.getElementById('campus-'+button.dataset.campus);
  button.addEventListener('click',()=>{dialog.showModal();dialog.querySelector('[data-close-campus]').focus()});
  dialog.querySelector('[data-close-campus]').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
  dialog.addEventListener('close',()=>button.focus({preventScroll:true}));
});
const filmDialog=document.getElementById('campus-film');
const filmButton=document.querySelector('[data-open-film]');
if(filmDialog&&filmButton){
  const video=filmDialog.querySelector('video');
  filmButton.addEventListener('click',()=>{
    filmDialog.showModal();if(!video.getAttribute('src'))video.src=video.dataset.src;
    video.play().catch(()=>{});filmDialog.querySelector('[data-close-film]').focus();
  });
  filmDialog.querySelector('[data-close-film]').addEventListener('click',()=>filmDialog.close());
  filmDialog.addEventListener('click',e=>{if(e.target===filmDialog)filmDialog.close()});
  filmDialog.addEventListener('close',()=>{video.pause();filmButton.focus({preventScroll:true})});
}
// Keep keyboard travelers in the relevant part of the oversized canvas.
diagonalScene?.querySelectorAll('a.canvas-tile,button.canvas-tile,.canvas-outro a').forEach(tile=>{
  tile.addEventListener('focus',()=>{
    if(!desktopChoreography.matches||!motion.matches)return;
    const bounds=tile.getBoundingClientRect();
    if(bounds.left>=0&&bounds.right<=innerWidth&&bounds.top>=0&&bounds.bottom<=innerHeight)return;
    const canvas=diagonalScene.querySelector('.school-canvas');
    const item=tile.closest('.canvas-tile,.canvas-outro');
    if(!item)return;
    const targetX=clamp((item.offsetLeft+item.offsetWidth/2-innerWidth/2)/Math.max(1,canvas.offsetWidth-innerWidth));
    const targetY=clamp((item.offsetTop+item.offsetHeight/2-innerHeight/2)/Math.max(1,canvas.offsetHeight-innerHeight));
    const p=clamp((targetX+targetY)/2);
    const top=scrollY+diagonalScene.getBoundingClientRect().top;
    window.scrollTo({top:top+p*(diagonalScene.offsetHeight-innerHeight),behavior:'instant'});
    queueStoryUpdate();
  });
});


// Animated, accessible school-level chooser and page disclosures.
const caDropdownMotion=matchMedia('(prefers-reduced-motion: no-preference)');
const caGuidanceAnimations=new WeakMap();
function caRevealLevel(block, before, item) {
  if (!block || !caDropdownMotion.matches || !block.animate) return;
  const previous=caGuidanceAnimations.get(block);
  if(previous){previous.height.cancel();previous.text?.cancel();}
  block.style.height='';block.style.overflow='';
  const after=block.getBoundingClientRect().height;
  block.style.overflow='hidden';
  const height=block.animate([{height:before+'px'},{height:after+'px'}],{duration:430,easing:'cubic-bezier(.22,1,.36,1)',fill:'both'});
  const text=item?.animate([{opacity:0,transform:'translateY(9px)'},{opacity:1,transform:'translateY(0)'}],{duration:460,easing:'cubic-bezier(.22,1,.36,1)',fill:'both'});
  const next={height,text};caGuidanceAnimations.set(block,next);
  height.onfinish=()=>{if(caGuidanceAnimations.get(block)!==next)return;block.style.overflow='';height.cancel();if(!text)caGuidanceAnimations.delete(block);};
  if(text)text.onfinish=()=>{if(caGuidanceAnimations.get(block)!==next)return;text.cancel();caGuidanceAnimations.delete(block);};
}
function caEnhanceSelect(select,index) {
  if(!select||select.multiple||select.size>1||select.dataset.caEnhanced)return;
  const shell=document.createElement('div');shell.className='ca-select-shell';
  const trigger=document.createElement('button');trigger.type='button';trigger.className='ca-select-trigger';trigger.id=(select.id||'ca-select-'+index)+'-trigger';
  const optionText=document.createElement('span');optionText.id=trigger.id+'-value';optionText.className='ca-select-value';
  const chevron=document.createElement('span');chevron.className='ca-select-chevron';chevron.setAttribute('aria-hidden','true');
  const list=document.createElement('div');list.className='ca-select-panel';list.id=trigger.id+'-list';list.setAttribute('role','listbox');list.setAttribute('aria-label','School level');list.inert=true;list.setAttribute('aria-hidden','true');
  trigger.setAttribute('aria-haspopup','listbox');trigger.setAttribute('aria-expanded','false');trigger.setAttribute('aria-controls',list.id);
  const label=select.labels&&select.labels[0];if(label){if(!label.id)label.id=trigger.id+'-label';label.htmlFor=trigger.id;trigger.setAttribute('aria-labelledby',label.id+' '+optionText.id);}else trigger.setAttribute('aria-labelledby',optionText.id);
  trigger.append(optionText,chevron);shell.append(trigger,list);
  select.after(shell);select.hidden=true;select.dataset.caEnhanced='true';
  let open=false,items=[],active=0;
  const opts=Array.from(select.options);
  opts.forEach((option,i)=>{const el=document.createElement('div');el.className='ca-select-option';el.id=list.id+'-'+i;el.setAttribute('role','option');el.tabIndex=-1;el.textContent=option.textContent;el.setAttribute('aria-disabled',String(option.disabled));if(option.disabled)el.classList.add('is-disabled');list.append(el);items.push(el);el.addEventListener('click',()=>choose(i));});
  function sync(){let i=select.selectedIndex;optionText.textContent=opts[i]?.textContent||'Select an option';items.forEach((el,j)=>el.setAttribute('aria-selected',String(j===i)));trigger.disabled=select.disabled;}
  function focusOption(i){let enabled=opts.map((o,j)=>o.disabled?-1:j).filter(j=>j!==-1);if(!enabled.length)return;active=enabled.includes(i)?i:enabled[0];items[active].focus({preventScroll:true});}
  function move(step){let enabled=opts.map((o,j)=>o.disabled?-1:j).filter(j=>j!==-1);if(!enabled.length)return;let n=enabled.indexOf(active);focusOption(enabled[(n+step+enabled.length)%enabled.length]);}
  function close(returnFocus=false){if(!open)return;open=false;shell.classList.remove('is-open');trigger.setAttribute('aria-expanded','false');if(returnFocus)trigger.focus({preventScroll:true});list.inert=true;list.setAttribute('aria-hidden','true');}
  function show(which){if(open||trigger.disabled)return;open=true;shell.classList.add('is-open');trigger.setAttribute('aria-expanded','true');list.inert=false;list.removeAttribute('aria-hidden');focusOption(which??Math.max(0,select.selectedIndex));}
  function choose(i){if(!opts[i]||opts[i].disabled)return;const changed=select.selectedIndex!==i;select.selectedIndex=i;sync();close(true);if(changed){select.dispatchEvent(new Event('input',{bubbles:true}));select.dispatchEvent(new Event('change',{bubbles:true}));}}
  trigger.addEventListener('click',()=>open?close(true):show());
  trigger.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'||e.key==='Home'||e.key==='End'){e.preventDefault();if(!open)show(e.key==='Home'?0:e.key==='End'?opts.length-1:undefined);else if(e.key==='Home'||e.key==='End')focusOption(e.key==='Home'?0:opts.length-1);else move(e.key==='ArrowDown'?1:-1);}});
  list.addEventListener('keydown',e=>{
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();move(e.key==='ArrowDown'?1:-1);}
    else if(e.key==='Home'||e.key==='End'){e.preventDefault();focusOption(e.key==='Home'?0:opts.length-1);}
    else if(e.key==='Enter'||e.key===' '){e.preventDefault();choose(active);}
    else if(e.key==='Escape'){e.preventDefault();e.stopPropagation();close(true);}
    else if(e.key==='Tab'){close(true);}
    else if(e.key.length===1&&!e.ctrlKey&&!e.metaKey&&!e.altKey){const q=e.key.toLocaleLowerCase();const m=opts.findIndex(o=>!o.disabled&&o.textContent.trim().toLocaleLowerCase().startsWith(q));if(m!==-1){e.preventDefault();focusOption(m);}}
  });
  document.addEventListener('pointerdown',e=>{if(open&&!shell.contains(e.target))close(false);});
  shell.addEventListener('focusout',e=>{if(open&&e.relatedTarget&&!shell.contains(e.relatedTarget))close(false);});
  select.addEventListener('change',sync);sync();
}
document.querySelectorAll('main select').forEach(caEnhanceSelect);

// Animate every content disclosure outside the navigation menu without scaling its heading.
const caPageDisclosureStates=new WeakMap();
document.querySelectorAll('main details').forEach(detail=>{
  const summary=detail.querySelector(':scope > summary');if(!summary)return;
  summary.addEventListener('click',event=>{
    event.preventDefault();
    const state=caPageDisclosureStates.get(detail), opening=!(state?.opening??detail.open);
    if(!caDropdownMotion.matches||!detail.animate){if(state?.animation)state.animation.cancel();if(state?.content)state.content.forEach(a=>a.cancel());detail.style.height='';detail.style.overflow='';detail.open=opening;caPageDisclosureStates.delete(detail);return;}
    const from=detail.getBoundingClientRect().height;
    if(state?.animation)state.animation.cancel();if(state?.content)state.content.forEach(a=>a.cancel());
    detail.style.height='';detail.style.overflow='hidden';
    detail.open=opening;const to=detail.getBoundingClientRect().height;detail.open=true;
    const content=Array.from(detail.children).filter(el=>el!==summary);
    const effects=content.map(el=>el.animate(opening?[{opacity:0,transform:'translateY(-6px)'},{opacity:1,transform:'translateY(0)'}]:[{opacity:1,transform:'translateY(0)'},{opacity:0,transform:'translateY(-4px)'}],{duration:opening?410:260,easing:'cubic-bezier(.22,1,.36,1)',fill:'both'}));
    const animation=detail.animate([{height:from+'px'},{height:to+'px'}],{duration:opening?460:380,easing:'cubic-bezier(.22,1,.36,1)',fill:'both'});
    const next={opening,animation,content:effects};caPageDisclosureStates.set(detail,next);
    animation.onfinish=()=>{if(caPageDisclosureStates.get(detail)!==next)return;detail.open=opening;detail.style.height='';detail.style.overflow='';caPageDisclosureStates.delete(detail);animation.cancel();effects.forEach(a=>a.cancel());};
  });
});
