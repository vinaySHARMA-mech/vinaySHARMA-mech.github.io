// Theme toggle, mobile menu, research slideshow, and video playback management.
(function () {
  var root = document.documentElement;
  var themeBtn = document.getElementById('theme-btn');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var t = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = t;
    localStorage.setItem('theme', t);
  });

  var menuBtn = document.getElementById('menu-btn');
  var nav = document.getElementById('nav');
  if (menuBtn && nav) menuBtn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Play inline looping videos only while visible (saves CPU/battery); none at all for reduced motion.
  var vids = document.querySelectorAll('video[autoplay]');
  if (reduceMotion) {
    vids.forEach(function (v) { v.removeAttribute('autoplay'); v.pause(); v.controls = true; });
  } else if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { var p = e.target.play(); if (p && p.catch) p.catch(function () {}); }
        else e.target.pause();
      });
    }, { threshold: 0.15 });
    vids.forEach(function (v) { io.observe(v); });
  }

  // ---------------- slideshow ----------------
  var show = document.getElementById('showcase');
  if (!show) return;
  var slides = Array.prototype.slice.call(show.querySelectorAll('.slide'));
  var dotsBox = show.querySelector('.dots');
  var bar = show.querySelector('.progress i');
  var pauseBtn = show.querySelector('[data-act="pause"]');
  var DURATION = 9000;
  var idx = 0, acc = 0, last = performance.now(), paused = reduceMotion, hover = false, visible = true;

  var dots = slides.map(function (_, i) {
    var d = document.createElement('button');
    d.className = 'dot' + (i === 0 ? ' active' : '');
    d.setAttribute('role', 'tab');
    d.setAttribute('aria-label', 'Go to slide ' + (i + 1));
    d.addEventListener('click', function () { go(i, true); });
    dotsBox.appendChild(d);
    return d;
  });

  function loadVideo(s) {
    var v = s.querySelector('video');
    if (v && !v.src && v.dataset.src) v.src = v.dataset.src;
    return v;
  }
  function playActive() {
    slides.forEach(function (s, i) {
      var v = s.querySelector('video');
      if (!v) return;
      if (i === idx && visible && !reduceMotion) { loadVideo(s); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      else v.pause();
    });
    // warm up the next slide's video
    loadVideo(slides[(idx + 1) % slides.length]);
  }
  function go(i, user) {
    slides[idx].classList.remove('active'); dots[idx].classList.remove('active');
    idx = (i + slides.length) % slides.length;
    slides[idx].classList.add('active'); dots[idx].classList.add('active');
    acc = 0;
    playActive();
  }
  function tick(now) {
    var dt = Math.min(100, now - last); last = now;
    if (!paused && !hover && visible) {
      acc += dt;
      if (acc >= DURATION) go(idx + 1);
    }
    if (bar) bar.style.width = Math.min(100, (acc / DURATION) * 100) + '%';
    requestAnimationFrame(tick);
  }

  show.addEventListener('mouseenter', function () { hover = true; });
  show.addEventListener('mouseleave', function () { hover = false; });
  show.querySelector('[data-act="prev"]').addEventListener('click', function () { go(idx - 1, true); });
  show.querySelector('[data-act="next"]').addEventListener('click', function () { go(idx + 1, true); });
  function setPaused(p) {
    paused = p;
    pauseBtn.setAttribute('aria-label', p ? 'Play slideshow' : 'Pause slideshow');
    pauseBtn.innerHTML = p
      ? '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 5v14l12-7z"/></svg>'
      : '<svg viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>';
  }
  pauseBtn.addEventListener('click', function () { setPaused(!paused); });
  setPaused(paused);

  show.setAttribute('tabindex', '0');
  show.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') go(idx - 1, true);
    if (e.key === 'ArrowRight') go(idx + 1, true);
  });
  var x0 = null;
  show.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  show.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) go(idx + (dx < 0 ? 1 : -1), true);
    x0 = null;
  });

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      visible = entries[0].isIntersecting;
      playActive();
    }, { threshold: 0.2 }).observe(show);
  }

  playActive();
  requestAnimationFrame(tick);
})();

// Click-to-play YouTube: nothing loads from YouTube until the visitor clicks.
document.querySelectorAll('.yt[data-id]').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + btn.dataset.id + '?autoplay=1&rel=0';
    f.title = btn.getAttribute('aria-label') || 'YouTube video';
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
    f.allowFullscreen = true;
    btn.replaceWith(f);
  });
});
