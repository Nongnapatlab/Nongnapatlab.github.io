const root = document.documentElement;
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- loader ---------- */
const loader = document.querySelector('.loader');
const count = document.querySelector('.loader__count');
document.querySelectorAll('.loader__name span').forEach((s, i) => s.style.setProperty('--i', i));

function finishLoading() {
  loader.classList.add('is-done');
  document.body.classList.remove('is-loading');
  document.body.classList.add('is-ready');
  setTimeout(() => loader.remove(), 1100);
}

if (!loader) {
  // project pages have no intro loader
} else if (reduceMotion || root.classList.contains('no-intro')) {
  loader.remove();
  document.body.classList.add('is-ready');
} else {
  document.body.classList.add('is-loading');
  const start = performance.now();
  const duration = 1300;
  (function tick(now) {
    const p = Math.min((now - start) / duration, 1);
    count.textContent = Math.round(p * 100);
    if (p < 1) requestAnimationFrame(tick);
    else setTimeout(finishLoading, 200);
  })(start);
}

/* ---------- theme toggle ---------- */
document.querySelector('.theme-toggle').addEventListener('click', () => {
  const isDark = root.dataset.theme
    ? root.dataset.theme === 'dark'
    : window.matchMedia('(prefers-color-scheme: dark)').matches;
  root.dataset.theme = isDark ? 'light' : 'dark';
  try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
});

/* ---------- rotating word ---------- */
const words = [...document.querySelectorAll('.rotator b')];
let current = 0;
if (words.length && !reduceMotion) {
  setInterval(() => {
    const prev = words[current];
    current = (current + 1) % words.length;
    prev.classList.replace('is-on', 'is-out');
    setTimeout(() => prev.classList.remove('is-out'), 600);
    words[current].classList.add('is-on');
  }, 2200);
}

/* ---------- scroll reveal ---------- */
const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (e.isIntersecting) {
      e.target.classList.add('is-in');
      io.unobserve(e.target);
    }
  });
}, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });

document.querySelectorAll('.reveal, .contact').forEach((el, i) => {
  // stagger siblings inside grids
  const siblings = el.parentElement ? [...el.parentElement.children].filter((c) => c.classList.contains('reveal')) : [];
  el.style.transitionDelay = `${Math.max(siblings.indexOf(el), 0) * 80}ms`;
  io.observe(el);
});

/* ---------- custom cursor + magnetic buttons (mouse only) ---------- */
if (window.matchMedia('(hover: hover) and (pointer: fine)').matches && !reduceMotion) {
  const cursor = document.querySelector('.cursor');
  let x = innerWidth / 2, y = innerHeight / 2, cx = x, cy = y;

  addEventListener('mousemove', (e) => {
    x = e.clientX; y = e.clientY;
    cursor.style.opacity = 1;
  });
  (function follow() {
    cx += (x - cx) * 0.18;
    cy += (y - cy) * 0.18;
    cursor.style.transform = `translate(${cx}px, ${cy}px) translate(-50%, -50%)`;
    requestAnimationFrame(follow);
  })();

  document.querySelectorAll('a, button').forEach((el) => {
    el.addEventListener('mouseenter', () => cursor.classList.add('is-big'));
    el.addEventListener('mouseleave', () => cursor.classList.remove('is-big'));
  });

  document.querySelectorAll('.magnetic').forEach((btn) => {
    btn.addEventListener('mousemove', (e) => {
      const r = btn.getBoundingClientRect();
      const dx = e.clientX - (r.left + r.width / 2);
      const dy = e.clientY - (r.top + r.height / 2);
      btn.style.transform = `translate(${dx * 0.25}px, ${dy * 0.35}px)`;
    });
    btn.addEventListener('mouseleave', () => { btn.style.transform = ''; });
  });

  // slight parallax on hero visual
  const visual = document.querySelector('.hero__visual');
  if (visual) addEventListener('mousemove', (e) => {
    const rx = (e.clientX / innerWidth - 0.5) * 14;
    const ry = (e.clientY / innerHeight - 0.5) * 14;
    visual.style.transform = `translate(${rx}px, ${ry}px)`;
  });
}

/* ---------- lightbox (project pages) ---------- */
const lightbox = document.querySelector('.lightbox');
if (lightbox) {
  const items = [...document.querySelectorAll('.zoom')];
  const img = lightbox.querySelector('img');
  const cap = lightbox.querySelector('figcaption');
  let index = 0, lastFocus = null;

  const show = (i) => {
    index = (i + items.length) % items.length;
    img.src = items[index].dataset.src;
    img.alt = items[index].dataset.caption;
    cap.textContent = `${items[index].dataset.caption}  ·  ${index + 1} / ${items.length}`;
  };
  const open = (i) => {
    lastFocus = document.activeElement;
    show(i);
    lightbox.hidden = false;
    requestAnimationFrame(() => lightbox.classList.add('is-open'));
    document.body.style.overflow = 'hidden';
    lightbox.querySelector('.lightbox__close').focus();
  };
  const close = () => {
    lightbox.classList.remove('is-open');
    document.body.style.overflow = '';
    setTimeout(() => { lightbox.hidden = true; }, 250);
    if (lastFocus) lastFocus.focus();
  };

  items.forEach((el, i) => el.addEventListener('click', () => open(i)));
  lightbox.querySelector('.lightbox__close').addEventListener('click', close);
  lightbox.querySelector('.lightbox__prev').addEventListener('click', () => show(index - 1));
  lightbox.querySelector('.lightbox__next').addEventListener('click', () => show(index + 1));
  lightbox.addEventListener('click', (e) => { if (e.target === lightbox) close(); });
  addEventListener('keydown', (e) => {
    if (lightbox.hidden) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(index - 1);
    if (e.key === 'ArrowRight') show(index + 1);
  });

  // swipe on touch screens
  let startX = null;
  lightbox.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; }, { passive: true });
  lightbox.addEventListener('touchend', (e) => {
    if (startX === null) return;
    const dx = e.changedTouches[0].clientX - startX;
    if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
    startX = null;
  });
}
