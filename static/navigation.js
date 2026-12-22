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
if (hero) {
  const frames = [...hero.querySelectorAll('.campus-frame')];
  const controls = hero.querySelector('.campus-controls');
  const [previous, next] = controls.querySelectorAll('button');
  const index = controls.querySelector('.campus-index span');
  const status = controls.querySelector('.photo-status');
  let active = 0;
  let requested = 0;

  async function advance(offset) {
    requested = (requested + offset + frames.length) % frames.length;
    const target = requested;
    if (target === active) return;
    const image = frames[target].querySelector('img');
    image.loading = 'eager';
    try { await image.decode(); } catch {
      if (target === requested) status.textContent = 'Photo unavailable. Try another photo.';
      return;
    }
    if (target !== requested || target === active) return;
    frames[active].setAttribute('aria-hidden', 'true');
    frames[target].setAttribute('aria-hidden', 'false');
    active = target;
    if (motion.matches) image.animate([{translate: (offset * 8) + 'px 0'}, {translate:'0 0'}], {duration:280,easing:'cubic-bezier(.18,.75,.22,1)'});
    index.textContent = String(active + 1).padStart(2, '0');
    controls.style.setProperty('--position', active);
    status.textContent = (active + 1) + ' of ' + frames.length + '. ' + image.alt;
  }
  previous.addEventListener('click', () => advance(-1));
  next.addEventListener('click', () => advance(1));
  controls.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      advance(event.key === 'ArrowLeft' ? -1 : 1);
    }
  });
  let start;
  hero.addEventListener('touchstart', event => {
    start = event.touches.length === 1 && !event.target.closest('a,button') ? event.touches[0] : null;
  }, {passive: true});
  hero.addEventListener('touchend', event => {
    if (!start) return;
    const dx = event.changedTouches[0].clientX - start.clientX;
    const dy = event.changedTouches[0].clientY - start.clientY;
    if (Math.abs(dx) > Math.max(52, Math.abs(dy) * 1.7)) advance(dx < 0 ? 1 : -1);
    start = null;
  }, {passive: true});
  controls.hidden = false;
}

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

const viewer = document.querySelector(".photo-dialog");
const photoLinks = [...document.querySelectorAll(".photo-open")];
if (viewer && typeof viewer.showModal === "function") {
  const image = viewer.querySelector("#viewer-image");
  const caption = viewer.querySelector("#viewer-caption");
  const source = viewer.querySelector("#viewer-source");
  let selected = null;
  let returnFocus = null;
  let previousOverflow = "";

  let desired = null;
  let photoTicket = 0;
  async function showPhoto(link, offset=1) {
    desired = link;
    const ticket = ++photoTicket;
    const prepared = new Image(); prepared.src=link.href;
    try { await prepared.decode(); } catch { return false; }
    if(ticket!==photoTicket) return false;
    selected = link;
    image.src = link.href;
    image.alt = link.querySelector("img").alt;
    caption.textContent = link.dataset.caption;
    source.href = link.dataset.source;
    if(motion.matches) image.animate([{translate:(offset*8)+'px 0'}, {translate:'0 0'}], {duration:280,easing:ease});
    return true;
  }
  function move(offset) {
    const visible = photoLinks.filter(link => !link.closest("[hidden]"));
    showPhoto(visible[(visible.indexOf(desired || selected) + offset + visible.length) % visible.length], offset);
  }
  photoLinks.forEach(link => link.addEventListener("click", async event => {
    // Preserve normal new-tab and download link behavior.
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    returnFocus = link;
    if(!await showPhoto(link)) return;
    previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    viewer.showModal();
    viewer.querySelector("[data-viewer-close]").focus();
  }));
  viewer.querySelector("[data-viewer-close]").addEventListener("click", () => viewer.close());
  viewer.querySelector("[data-viewer-prev]").addEventListener("click", () => move(-1));
  viewer.querySelector("[data-viewer-next]").addEventListener("click", () => move(1));
  viewer.addEventListener("keydown", event => {
    if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
      event.preventDefault();
      move(event.key === "ArrowLeft" ? -1 : 1);
    }
  });
  viewer.addEventListener("click", event => {
    if (event.target === viewer) {
      const rect = viewer.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) viewer.close();
    }
  });
  viewer.addEventListener("close", () => {
    photoTicket++; desired=selected;
    document.body.style.overflow = previousOverflow;
    returnFocus?.focus();
  });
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
// A pair of school portraits at a time. Keep the first pair as the static fallback.
document.querySelectorAll('[data-reel]').forEach(reel => {
  const slides = [...reel.querySelectorAll('.reel-pair')];
  const caption = reel.querySelector('figcaption span');
  const toggle = reel.querySelector('button');
  let active = 0, timer, generation = 0, visible = false;
  let playing = motion.matches && !navigator.connection?.saveData;
  function schedule() {
    clearTimeout(timer);
    const request = ++generation;
    toggle.textContent = playing ? 'Pause photos' : 'Play photos';
    if (!playing || !visible || document.hidden) return;
    timer = setTimeout(async () => {
      const next = (active + 1) % slides.length;
      try {
        await Promise.all([...slides[next].querySelectorAll('img')].map(img => {
          img.loading = 'eager';
          return img.decode();
        }));
      } catch {
        if (request === generation) { playing = false; schedule(); }
        return;
      }
      if (request !== generation) return;
      slides[active].hidden = true;
      slides[next].hidden = false;
      caption.textContent = slides[next].dataset.caption;
      if (motion.matches) slides[next].animate([{translate:'8px 0'}, {translate:'0 0'}], {duration:280, easing:ease});
      active = next;
      schedule();
    }, 4500);
  }
  toggle.hidden = false;
  toggle.addEventListener('click', () => { playing = !playing; schedule(); });
  motion.addEventListener('change', () => { if (!motion.matches) playing = false; schedule(); });
  document.addEventListener('visibilitychange', schedule);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      schedule();
    }, {threshold:0.15}).observe(reel);
  } else { visible = true; schedule(); }
});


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
