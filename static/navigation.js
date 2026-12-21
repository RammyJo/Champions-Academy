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

// Keep content visible by default, including during deep links and keyboard navigation.
if (motion.matches && 'IntersectionObserver' in window && Element.prototype.animate) {
  const observer = new IntersectionObserver(entries => {
    const seen = new Map();
    for (const {target, isIntersecting, boundingClientRect} of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(target);
      if (!motion.matches || boundingClientRect.top < 40 || target.matches(':focus-within')) continue;
      const order = seen.get(target.parentElement) || 0;
      seen.set(target.parentElement, order + 1);
      const portrait = target.matches('.story-small');
      const enter = target.animate([
        {opacity: .15, translate: '0 26px', rotate: portrait ? '-10deg' : '0deg'},
        {opacity: 1, translate: '0 0', rotate: '0deg'}
      ], {duration: portrait ? 900 : 680, delay: portrait ? 130 : Math.min(order, 3) * 85,
          fill: 'backwards', easing: 'cubic-bezier(.2,.72,.2,1)'});
      const finish = () => enter.finish();
      target.addEventListener('focusin', finish, {once:true});
      enter.onfinish = () => target.removeEventListener('focusin', finish);
    }
  }, {rootMargin:'0px 0px -4% 0px'});
  document.querySelectorAll('.section-intro,.program-card,.values-pair article,.moment-card,.steps li,.notice,.timeline li,.story-copy,.story-main,.story-small,.program-detail > div,.archive-list li,.directory > div,.formation > div,.formation li,.invite .wrap,.area-list article')
    .forEach(element => observer.observe(element));
  motion.addEventListener('change', () => {
    if (!motion.matches) {
      observer.disconnect();
      document.getAnimations().filter(a => !a.animationName && !a.transitionProperty).forEach(a => a.cancel());
    }
  });
}

const filters = document.querySelector(".gallery-filters");
const cards = [...document.querySelectorAll(".all-moments .moment-card")];
if (filters) {
  const count = document.querySelector(".gallery-count");
  function filterPhotos(category) {
    filters.querySelectorAll("button").forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.filter === category));
    });
    cards.forEach(card => { card.hidden = category !== "All moments" && card.dataset.category !== category; });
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

  function showPhoto(link) {
    selected = link;
    image.src = link.href;
    image.alt = link.querySelector("img").alt;
    caption.textContent = link.dataset.caption;
    source.href = link.dataset.source;
  }
  function move(offset) {
    const visible = photoLinks.filter(link => !link.closest("figure").hidden);
    showPhoto(visible[(visible.indexOf(selected) + offset + visible.length) % visible.length]);
  }
  photoLinks.forEach(link => link.addEventListener("click", event => {
    // Preserve normal new-tab and download link behavior.
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    returnFocus = link;
    showPhoto(link);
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
