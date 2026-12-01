// Marah — yoga website samples. Small, dependency-free behaviour.
(function () {
  var root = document.documentElement;
  root.classList.add('js');
  window.addEventListener('load', function () { root.classList.add('loaded'); });

  // Header background after scrolling; phone "Book" bar after the hero.
  var header = document.querySelector('.site-header');
  var bar = document.querySelector('.book-bar');
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle('scrolled', y > 24);
    if (bar) bar.classList.toggle('show', y > window.innerHeight * 0.6);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile menu.
  var toggle = document.querySelector('.nav-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = root.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () {
        root.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });
  }

  // Reveal on scroll. Elements are visible by default; this only animates them in.
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Gallery strip arrows.
  document.querySelectorAll('[data-strip]').forEach(function (wrap) {
    var strip = document.getElementById(wrap.getAttribute('data-strip'));
    if (!strip) return;
    wrap.querySelectorAll('button').forEach(function (b) {
      b.addEventListener('click', function () {
        var dir = b.getAttribute('data-dir') === 'prev' ? -1 : 1;
        strip.scrollBy({ left: dir * Math.min(strip.clientWidth * 0.8, 520), behavior: 'smooth' });
      });
    });
  });

  // Toast helper.
  var toast = document.createElement('div');
  toast.className = 'toast';
  toast.setAttribute('role', 'status');
  document.body.appendChild(toast);
  var t;
  function say(msg) {
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(t);
    t = setTimeout(function () { toast.classList.remove('show'); }, 3200);
  }

  // Booking links: on the live site these open Marah's existing booking page.
  document.querySelectorAll('[data-book]').forEach(function (a) {
    a.addEventListener('click', function (ev) {
      if (a.getAttribute('href') === '#book-link') {
        ev.preventDefault();
        var what = a.getAttribute('data-book');
        say('Sample: this opens Marah’s booking page' + (what ? ' for ' + what : '') + '.');
      }
    });
  });

  // Enquiry form (demo: nothing is sent).
  document.querySelectorAll('form[data-demo]').forEach(function (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var name = (form.querySelector('[name="name"]') || {}).value || '';
      var first = name.trim().split(' ')[0];
      var done = document.createElement('div');
      done.className = 'form-done';
      done.innerHTML = '<p class="eyebrow">Message received</p><h3>Salamat' + (first ? ', ' + first.replace(/[<>&"]/g, '') : '') + '.</h3>' +
        '<p>Marah replies within two days. This is a sample, so nothing was sent.</p>';
      form.replaceWith(done);
      done.setAttribute('tabindex', '-1');
      done.focus();
    });
  });
})();
