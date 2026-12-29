/* The Garhwal Trail Company — tgtc.in
   Scroll-driven trail animations. Everything here is optional polish:
   the site is fully readable with JS disabled. */
(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  var motionOK = !reduced.matches;
  reduced.addEventListener('change', function (e) {
    motionOK = !e.matches;
    if (e.matches) { stopAll(); } else { startAll(); }
  });

  var rafId = null, tasks = [];
  function onFrame(fn) { tasks.push(fn); }
  function tick() { for (var i = 0; i < tasks.length; i++) tasks[i](); rafId = null; }
  function schedule() { if (rafId === null) rafId = requestAnimationFrame(tick); }
  function stopAll() { if (rafId !== null) { cancelAnimationFrame(rafId); rafId = null; } }
  function startAll() { schedule(); }

  /* ---------- Mobile nav ---------- */
  var toggle = document.querySelector('.navtoggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('is-open', !open);
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('is-open');
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('is-open');
        toggle.focus();
      }
    });
  }

  /* ---------- Sticky header state ---------- */
  var header = document.querySelector('.header');
  if (header && !header.classList.contains('header--solid')) {
    var sentinel = document.createElement('div');
    sentinel.style.cssText = 'position:absolute;top:0;height:1px;width:1px';
    document.body.prepend(sentinel);
    new IntersectionObserver(function (es) {
      header.classList.toggle('is-stuck', !es[0].isIntersecting);
    }).observe(sentinel);
  }

  /* ---------- Reveal on scroll ---------- */
  var revealables = document.querySelectorAll('.reveal');
  if (revealables.length) {
    if (!('IntersectionObserver' in window)) {
      revealables.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var ro = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('is-in'); ro.unobserve(en.target); }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      revealables.forEach(function (el) { ro.observe(el); });
    }
  }

  /* ---------- Hero parallax ridges ---------- */
  var layers = document.querySelectorAll('[data-parallax]');
  if (layers.length) {
    onFrame(function () {
      var y = window.scrollY;
      if (y > window.innerHeight * 1.2) return;
      for (var i = 0; i < layers.length; i++) {
        var sp = parseFloat(layers[i].getAttribute('data-parallax')) || 0;
        layers[i].style.transform = 'translate3d(0,' + (y * sp).toFixed(2) + 'px,0)';
      }
    });
  }

  /* ---------- The trail rail: a route that draws as you scroll,
       with a walker that follows it. This is the logo's trail motif,
       carried down the page. ---------- */
  var rail = document.querySelector('.trailrail');
  if (rail) {
    var bg = rail.querySelector('.rail-bg');
    var fg = rail.querySelector('.rail-fg');
    var walker = rail.querySelector('.rail-walker');
    var len = bg ? bg.getTotalLength() : 0;
    if (len) {
      fg.style.strokeDasharray = len;
      fg.style.strokeDashoffset = len;
      onFrame(function () {
        var doc = document.documentElement;
        var max = doc.scrollHeight - window.innerHeight;
        var p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
        fg.style.strokeDashoffset = (len * (1 - p)).toFixed(2);
        if (walker) {
          var pt = bg.getPointAtLength(len * p);
          walker.setAttribute('transform', 'translate(' + pt.x.toFixed(2) + ',' + pt.y.toFixed(2) + ')');
        }
      });
    }
  }

  /* ---------- Altitude profiles: draw the line, then pop the day dots ---------- */
  var profiles = document.querySelectorAll('[data-profile]');
  profiles.forEach(function (svg) {
    var line = svg.querySelector('.pf-line');
    var area = svg.querySelector('.pf-area');
    var dots = svg.querySelectorAll('.pf-dot');
    if (!line) return;
    var L = line.getTotalLength();
    function reset() {
      line.style.strokeDasharray = L;
      line.style.strokeDashoffset = L;
      if (area) area.style.opacity = 0;
      dots.forEach(function (d) { d.style.opacity = 0; d.style.transformOrigin = 'center'; });
    }
    function play() {
      line.style.transition = 'stroke-dashoffset 1.5s cubic-bezier(.22,.61,.36,1)';
      line.style.strokeDashoffset = 0;
      if (area) { area.style.transition = 'opacity .9s .4s ease'; area.style.opacity = 1; }
      dots.forEach(function (d, i) {
        d.style.transition = 'opacity .35s ' + (0.5 + i * 0.1) + 's ease';
        d.style.opacity = 1;
      });
      walkProfile(svg, line, 1500);
    }
    if (!motionOK) { return; }
    reset();
    new IntersectionObserver(function (es, obs) {
      if (es[0].isIntersecting) { play(); obs.disconnect(); }
    }, { threshold: 0.3 }).observe(svg);
  });


  /* ---------- A hiker walking the altitude profile as the line draws ---------- */
  function walkProfile(svg, line, dur) {
    var hiker = svg.querySelector('.pf-hiker');
    if (!hiker) return;
    var L = line.getTotalLength();
    hiker.classList.add('is-on');
    var t0 = null;
    (function step(ts) {
      if (t0 === null) t0 = ts;
      var p = Math.min(1, (ts - t0) / dur);
      var e = 1 - Math.pow(1 - p, 3);
      var pt = line.getPointAtLength(L * e);
      hiker.setAttribute('transform', 'translate(' + pt.x.toFixed(1) + ',' + (pt.y - 7).toFixed(1) + ')');
      if (p < 1) requestAnimationFrame(step);
    })(performance.now());
  }

  /* ---------- Dashed route dividers that trace themselves ---------- */
  document.querySelectorAll('[data-traildiv]').forEach(function (svg) {
    var draw = svg.querySelector('.td-draw');
    if (!draw) return;
    var L = draw.getTotalLength();
    if (!motionOK) { draw.style.strokeDasharray = '1 11'; return; }
    draw.style.strokeDasharray = L;
    draw.style.strokeDashoffset = L;
    new IntersectionObserver(function (es, obs) {
      if (!es[0].isIntersecting) return;
      obs.disconnect();
      draw.style.transition = 'stroke-dashoffset 1.6s cubic-bezier(.22,.61,.36,1)';
      draw.style.strokeDashoffset = 0;
    }, { threshold: 0.4 }).observe(svg);
  });

  /* ---------- Count-up stats ---------- */
  var counters = document.querySelectorAll('[data-count]');
  counters.forEach(function (el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    if (isNaN(target)) return;
    if (!motionOK) { el.textContent = target.toLocaleString('en-IN') + suffix; return; }
    new IntersectionObserver(function (es, obs) {
      if (!es[0].isIntersecting) return;
      obs.disconnect();
      var t0 = null, dur = 1400;
      (function step(ts) {
        if (t0 === null) t0 = ts;
        var p = Math.min(1, (ts - t0) / dur);
        var eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * eased).toLocaleString('en-IN') + (p === 1 ? suffix : '');
        if (p < 1) requestAnimationFrame(step);
      })(performance.now());
    }, { threshold: 0.5 }).observe(el);
  });

  /* ---------- Trek filter on the treks grid ---------- */
  var filterBar = document.querySelector('[data-filter-bar]');
  if (filterBar) {
    var cards = Array.prototype.slice.call(document.querySelectorAll('[data-trek]'));
    filterBar.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-f]');
      if (!b) return;
      var f = b.getAttribute('data-f');
      filterBar.querySelectorAll('button[data-f]').forEach(function (x) {
        var on = x === b;
        x.setAttribute('aria-pressed', String(on));
        x.classList.toggle('btn--accent', on);
        x.classList.toggle('btn--ghost', !on);
      });
      cards.forEach(function (c) {
        var show = f === 'all' || (c.getAttribute('data-grade') || '').toLowerCase() === f;
        c.hidden = !show;
      });
    });
  }

  /* ---------- Hide images that have not been fetched yet,
       so the SVG artwork behind them shows instead of a broken icon ---------- */
  document.querySelectorAll('.card__media img, .shot img').forEach(function (img) {
    img.addEventListener('error', function () { img.style.display = 'none'; }, { once: true });
  });

  /* ---------- Contact form: no backend yet, so hand off to mail ---------- */
  var form = document.querySelector('[data-mailto]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var to = form.getAttribute('data-mailto');
      var subject = 'Trek enquiry: ' + (d.get('trek') || 'General');
      var body =
        'Name: ' + (d.get('name') || '') + '\n' +
        'Phone: ' + (d.get('phone') || '') + '\n' +
        'Email: ' + (d.get('email') || '') + '\n' +
        'Trek: ' + (d.get('trek') || '') + '\n' +
        'Group size: ' + (d.get('people') || '') + '\n' +
        'Preferred month: ' + (d.get('month') || '') + '\n\n' +
        (d.get('message') || '');
      window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);
    });
  }

  /* ---------- Current year ---------- */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  if (tasks.length) {
    window.addEventListener('scroll', schedule, { passive: true });
    window.addEventListener('resize', schedule, { passive: true });
    schedule();
  }
})();
