document.documentElement.classList.add("js");

const menu = document.querySelector("#menu");
const nav = document.querySelector("#primary");
const groups = [...nav.querySelectorAll("details")];
const mobile = matchMedia("(max-width: 940px)");

function setMenu(open) {
  menu.setAttribute("aria-expanded", String(open));
  nav.classList.toggle("open", open);
  if (!open) groups.forEach(group => { group.open = false; });
}

menu.addEventListener("click", () => setMenu(!nav.classList.contains("open")));
mobile.addEventListener("change", () => setMenu(false));

groups.forEach(group => {
  group.addEventListener("toggle", () => {
    if (group.open) groups.filter(other => other !== group).forEach(other => { other.open = false; });
  });
});

document.addEventListener("click", event => {
  if (!nav.contains(event.target) && !menu.contains(event.target)) setMenu(false);
});

document.addEventListener("keydown", event => {
  if (event.key !== "Escape") return;
  const group = groups.find(item => item.open);
  if (group) {
    group.open = false;
    group.querySelector("summary").focus();
  } else if (mobile.matches && nav.classList.contains("open")) {
    setMenu(false);
    menu.focus();
  }
});

const hero = document.querySelector('.hero');
const motion = matchMedia('(prefers-reduced-motion: no-preference)');


// Luminous timing, adapted for independent static pages.
const ease = 'cubic-bezier(.18,.75,.22,1)';
const curtain = document.querySelector('.page-curtain');
let arrival = false;
try {
  arrival = sessionStorage.getItem('champions-navigation') === location.pathname + location.search;
  sessionStorage.removeItem('champions-navigation');
} catch {}
if (arrival && motion.matches) curtain.classList.add('arriving');
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    entries.filter(e => e.isIntersecting).forEach(({target}, index) => {
      observer.unobserve(target);
      if (!motion.matches || target.matches(':focus-within')) return;
      const row = target.matches('.steps li,.area-list article,.formation li');
      const photo = target.matches('figure');
      target.animate([{translate:row ? '6px 0' : '0 '+(photo ? 6 : 8)+'px'}, {translate:'0 0'}],
        {duration:360,delay:Math.min(index*20,60),easing:ease,fill:'backwards'});
    });
  }, {threshold:.12,rootMargin:'0px 0px -24px 0px'});
  document.querySelectorAll('.hero h1,.pagehead h1,.section h2,.program-card,.story-main,.story-small,.moment-card,.steps li,.area-list article,.formation li,.timeline li,.directory>div')
    .forEach(el=>observer.observe(el));
  motion.addEventListener('change',()=>{if(!motion.matches) document.getAnimations().forEach(a=>a.cancel())});
}
let leaving = false;
let navigationTimer;
let destination;
function clearCurtain() {
  leaving = false;
  document.documentElement.classList.remove('is-leaving');
  curtain.classList.remove('arriving');
}
addEventListener('pageshow',event=>{if(event.persisted)clearCurtain()});
document.addEventListener('click',event=>{
  if (!motion.matches || event.defaultPrevented || event.button!==0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  const link=event.target.closest('a[href]');
  if (!link || link.hasAttribute('download') || (link.target && link.target!=='_self')) return;
  const url=new URL(link.href,location.href);
  if (url.origin!==location.origin || !/^https?:$/.test(url.protocol) || /\.(webp|png|jpg|pdf|zip)$/i.test(url.pathname)) return;
  if (url.pathname===location.pathname && url.search===location.search) return;
  event.preventDefault();
  if(leaving) return;
  leaving = true; destination=url;
  curtain.classList.remove('arriving');
  document.documentElement.classList.add('is-leaving');
  try { sessionStorage.setItem('champions-navigation',url.pathname+url.search) } catch {}
  navigationTimer=setTimeout(()=>location.assign(url.href),140);
});
motion.addEventListener('change',()=>{
  if(!motion.matches && leaving) {clearTimeout(navigationTimer);clearCurtain();location.assign(destination.href)}
});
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
function useLevel(level) {
  const valid = levels.includes(level) ? level : '';
  try { if (valid) sessionStorage.setItem('champions-level', valid); else sessionStorage.removeItem('champions-level'); } catch {}
  document.querySelectorAll('[data-level]').forEach(item => { item.hidden = item.dataset.level !== valid; });
  document.querySelectorAll('a[href^="/requirements/"], a[href^="/pre-register/"]').forEach(link => {
    const url = new URL(link.href); if (valid) url.searchParams.set('level', valid); else url.searchParams.delete('level');
    link.href = url.pathname + url.search;
  });
  return valid;
}
if (selectedLevel) {
  selectedLevel.value = useLevel(levels.includes(queryLevel) ? queryLevel : savedLevel);
  selectedLevel.addEventListener('change', () => useLevel(selectedLevel.value));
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
    if(motion.matches)panels[index].animate([{translate:(index>active?8:-8)+'px 0'},{translate:'0 0'}],{duration:280,easing:ease});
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

// Rotate current school-year scenes every 2.5 seconds, preserving their full frames.
document.querySelectorAll('[data-front-carousel]').forEach(carousel => {
  const track = carousel.querySelector('[data-front-track]');
  const slides = [...track.children];
  const previous = carousel.querySelector('[data-front-prev]');
  const next = carousel.querySelector('[data-front-next]');
  const toggle = carousel.querySelector('[data-front-toggle]');
  const counter = carousel.querySelector('[data-front-count]');
  const controls = carousel.querySelector('.front-controls');
  let index = 0, timer, visible = true, hovered = false, focused = false, ticket = 0;
  let paused = !motion.matches || Boolean(navigator.connection?.saveData);
  const preload = i => {
    const img = slides[i].querySelector('img');
    img.loading = 'eager';
    return img.decode();
  };
  function update(i) {
    index = i;
    slides.forEach((slide,n) => {slide.setAttribute('aria-hidden', String(n !== i));slide.inert = n !== i});
    counter.textContent = String(i+1).padStart(2,'0') + ' / ' + String(slides.length).padStart(2,'0');
    preload((i+1)%slides.length).catch(()=>{});
  }
  function schedule() {
    clearTimeout(timer);
    toggle.textContent = paused ? 'Play' : 'Pause';
    toggle.setAttribute('aria-label', paused ? 'Play front-page photos' : 'Pause front-page photos');
    if (!paused && visible && !hovered && !focused && !document.hidden) timer=setTimeout(()=>show(index+1),6500);
  }
  async function show(n) {
    const request=++ticket;
    n=(n+slides.length)%slides.length;
    try {await preload(n)} catch {if(request===ticket){paused=true;schedule()}return}
    if(request!==ticket)return;
    track.scrollTo({left:n*track.clientWidth,behavior:motion.matches?'smooth':'instant'});
    update(n);
    schedule();
  }
  previous.addEventListener('click',()=>show(index-1));
  next.addEventListener('click',()=>show(index+1));
  toggle.addEventListener('click',()=>{paused=!paused;focused=false;hovered=false;schedule()});
  carousel.addEventListener('keydown',event=>{
    if(event.key==='ArrowLeft'||event.key==='ArrowRight'){event.preventDefault();show(index+(event.key==='ArrowLeft'?-1:1))}
  });
  carousel.addEventListener('pointerenter',event=>{if(event.pointerType==='mouse'){hovered=true;schedule()}});
  carousel.addEventListener('pointerleave',()=>{hovered=false;schedule()});
  carousel.addEventListener('focusin',()=>{focused=true;schedule()});
  carousel.addEventListener('focusout',event=>{if(!carousel.contains(event.relatedTarget)){focused=false;schedule()}});
  track.addEventListener('pointerdown',()=>{clearTimeout(timer);ticket++},{passive:true});
  track.addEventListener('pointerup',schedule);
  track.addEventListener('pointercancel',schedule);
  let settleTimer;
  function settleScroll() {
    const n=Math.max(0,Math.min(slides.length-1,Math.round(track.scrollLeft/track.clientWidth)));
    if(n!==index){update(n);schedule()}
  }
  track.addEventListener('scrollend',settleScroll);
  track.addEventListener('scroll',()=>{clearTimeout(settleTimer);settleTimer=setTimeout(settleScroll,140)},{passive:true});
  document.addEventListener('visibilitychange',()=>{if(document.hidden){ticket++}schedule()});
  motion.addEventListener('change',()=>{if(!motion.matches)paused=true;schedule()});
  let frameWidth=track.clientWidth;
  new ResizeObserver(()=>{
    if(track.clientWidth!==frameWidth){frameWidth=track.clientWidth;track.scrollTo({left:index*frameWidth,behavior:'instant'})}
  }).observe(track);
  if('IntersectionObserver'in window)new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;if(!visible)ticket++;schedule()},{threshold:.2}).observe(carousel);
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
