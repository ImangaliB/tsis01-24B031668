/* Behaviour for the personal website: language switcher, mobile menu,
   active section in the navigation, reveal-on-scroll and the contact form.
   Text is only ever written with textContent / setAttribute, never parsed as HTML. */
(function () {
  'use strict';

  var I18N = window.I18N || {};
  var SUPPORTED = ['kk', 'ru', 'en'];
  var DEFAULT_LANG = 'en';
  var STORAGE_KEY = 'lang';
  var DESKTOP_MQ = '(min-width: 900px)'; /* keep in sync with the breakpoint in style.css */
  var MAX_URL_LENGTH = 8000; /* GitHub rejects longer request lines (D-01) */

  var root = document.documentElement;
  var current = DEFAULT_LANG;

  root.classList.add('js');

  var reduceMotion = !!(window.matchMedia &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches);

  function each(selector, fn, scope) {
    Array.prototype.forEach.call((scope || document).querySelectorAll(selector), fn);
  }

  /* ---------- Language ---------- */

  function isSupported(code) {
    return typeof code === 'string' && SUPPORTED.indexOf(code) !== -1 && !!I18N[code];
  }

  function t(key) {
    var dict = I18N[current] || {};
    if (Object.prototype.hasOwnProperty.call(dict, key)) { return dict[key]; }
    var fallback = I18N[DEFAULT_LANG] || {};
    return fallback[key];
  }

  function readStored() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function store(code) {
    try { window.localStorage.setItem(STORAGE_KEY, code); } catch (e) { /* private mode: ignore */ }
  }

  function fromUrl() {
    try { return new URLSearchParams(window.location.search).get('lang'); } catch (e) { return null; }
  }

  function fromNavigator() {
    var list = (navigator.languages && navigator.languages.length)
      ? navigator.languages : [navigator.language || ''];
    for (var i = 0; i < list.length; i++) {
      var code = String(list[i]).toLowerCase().slice(0, 2);
      if (isSupported(code)) { return code; }
    }
    return null;
  }

  function detectLanguage() {
    var candidates = [fromUrl(), readStored(), fromNavigator()];
    for (var i = 0; i < candidates.length; i++) {
      var c = candidates[i] ? String(candidates[i]).toLowerCase() : '';
      if (isSupported(c)) { return c; }
    }
    return DEFAULT_LANG;
  }

  function applyTexts() {
    each('[data-i18n]', function (el) {
      var value = t(el.getAttribute('data-i18n'));
      if (typeof value === 'string') { el.textContent = value; }
    });
    each('[data-i18n-attr]', function (el) {
      el.getAttribute('data-i18n-attr').split(';').forEach(function (pair) {
        var i = pair.indexOf(':');
        if (i < 1) { return; }
        var attr = pair.slice(0, i).trim();
        var value = t(pair.slice(i + 1).trim());
        if (typeof value === 'string') { el.setAttribute(attr, value); }
      });
    });
    var titleEl = document.querySelector('title[data-i18n]');
    var title = titleEl ? t(titleEl.getAttribute('data-i18n')) : null;
    if (typeof title === 'string') { document.title = title; }
  }

  function updateButtons() {
    each('[data-lang]', function (btn) {
      btn.setAttribute('aria-pressed', btn.getAttribute('data-lang') === current ? 'true' : 'false');
    });
  }

  /* Links to the home page (404 page) carry the language along. */
  function updateLangLinks() {
    each('a[data-lang-link]', function (a) {
      var target = a.getAttribute('data-lang-link');
      var hashAt = target.indexOf('#');
      var path = hashAt === -1 ? target : target.slice(0, hashAt);
      var hash = hashAt === -1 ? '' : target.slice(hashAt);
      a.setAttribute('href', path + '?lang=' + encodeURIComponent(current) + hash);
    });
  }

  function updateUrl() {
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', current);
      window.history.replaceState(window.history.state, '', url.pathname + url.search + url.hash);
    } catch (e) { /* file:// or old browser: ignore */ }
  }

  /* Remember the first text block visible at the top of the viewport so the
     visitor stays at the same place even if the new text has another length. */
  function captureAnchor() {
    if ((window.pageYOffset || 0) <= 0) { return null; }
    var header = document.querySelector('.site-header');
    var isMobile = !(window.matchMedia && window.matchMedia(DESKTOP_MQ).matches);
    var offset = header && isMobile &&
      window.getComputedStyle(header).position === 'sticky' ? header.offsetHeight : 0;
    var nodes = document.querySelectorAll('main h1, main h2, main h3, main p, main li, main dt, main dd, main label');
    for (var i = 0; i < nodes.length; i++) {
      var rect = nodes[i].getBoundingClientRect();
      if (rect.bottom > offset && rect.height > 0) { return { el: nodes[i], top: rect.top }; }
    }
    return null;
  }

  function restoreAnchor(anchor) {
    if (!anchor) { return; }
    var delta = anchor.el.getBoundingClientRect().top - anchor.top;
    if (Math.abs(delta) < 1) { return; }
    var top = (window.pageYOffset || 0) + delta;
    try {
      window.scrollTo({ top: top, left: 0, behavior: 'instant' });
    } catch (e) {
      window.scrollTo(0, top);
    }
  }

  function setLanguage(code, options) {
    var initial = options && options.initial;
    if (!isSupported(code)) { code = DEFAULT_LANG; }
    var anchor = initial ? null : captureAnchor();

    current = code;
    root.setAttribute('lang', code);
    applyTexts();
    updateButtons();
    updateLangLinks();

    if (initial && fromUrl() === code) {
      store(code); /* a shared ?lang= link is remembered too (FR-03, review R-11) */
    }

    if (!initial) {
      store(code);
      updateUrl();
      restoreAnchor(anchor);
    }
  }

  each('[data-lang]', function (btn) {
    btn.addEventListener('click', function () {
      setLanguage(btn.getAttribute('data-lang'));
    });
  });

  /* ---------- Mobile menu ---------- */

  var menuBtn = document.querySelector('[data-testid="menu"]');
  var nav = menuBtn ? document.getElementById(menuBtn.getAttribute('aria-controls')) : null;

  function isMenuOpen() {
    return !!menuBtn && menuBtn.getAttribute('aria-expanded') === 'true';
  }

  function setMenu(open, returnFocus) {
    if (!menuBtn || !nav) { return; }
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    nav.classList.toggle('is-open', open);
    if (!open && returnFocus) { menuBtn.focus(); }
  }

  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () { setMenu(!isMenuOpen()); });

    each('a', function (link) {
      link.addEventListener('click', function () { setMenu(false); });
    }, nav);

    document.addEventListener('keydown', function (event) {
      if ((event.key === 'Escape' || event.key === 'Esc') && isMenuOpen()) {
        setMenu(false, true);
      }
    });

    document.addEventListener('click', function (event) {
      if (isMenuOpen() && !nav.contains(event.target) && !menuBtn.contains(event.target)) {
        setMenu(false);
      }
    });

    if (window.matchMedia) {
      var desktop = window.matchMedia(DESKTOP_MQ);
      var onChange = function () { if (desktop.matches) { setMenu(false); } };
      if (desktop.addEventListener) { desktop.addEventListener('change', onChange); }
      else if (desktop.addListener) { desktop.addListener(onChange); }
    }
  }

  /* ---------- Active section + reveal on scroll ---------- */

  var sections = document.querySelectorAll('[data-section]');

  if ('IntersectionObserver' in window && sections.length) {
    var navLinks = {};
    each('.nav-list a[href^="#"]', function (a) { navLinks[a.getAttribute('href').slice(1)] = a; });

    var activeObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) { return; }
        var id = entry.target.id;
        Object.keys(navLinks).forEach(function (key) {
          if (key === id) { navLinks[key].setAttribute('aria-current', 'true'); }
          else { navLinks[key].removeAttribute('aria-current'); }
        });
      });
    }, { rootMargin: '-35% 0px -60% 0px' });

    Array.prototype.forEach.call(sections, function (s) { activeObserver.observe(s); });
  }

  if (!reduceMotion && 'IntersectionObserver' in window) {
    var revealEls = document.querySelectorAll('.reveal');
    root.classList.add('reveal-ready');
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    Array.prototype.forEach.call(revealEls, function (el) { revealObserver.observe(el); });
  }

  /* ---------- Contact form ---------- */

  var form = document.getElementById('contact-form');

  if (form) {
    var RULES = {
      name: { min: 2, max: 60, key: 'form.err.name' },
      subject: { min: 3, max: 100, key: 'form.err.subject' },
      message: { min: 10, max: 1000, key: 'form.err.message' }
    };
    var statusBox = document.getElementById('form-status');
    var statusText = document.getElementById('form-status-text');
    var statusLink = document.getElementById('form-status-link');

    var charLength = function (value) { return Array.from ? Array.from(value).length : value.length; };

    /* A message element keeps its key in data-i18n, so applyTexts() re-renders
       it automatically when the language changes. */
    var showMessage = function (el, key) {
      if (key) {
        el.setAttribute('data-i18n', key);
        el.textContent = t(key);
      } else {
        el.removeAttribute('data-i18n');
        el.textContent = '';
      }
    };

    var validateField = function (field) {
      var rule = RULES[field.name];
      if (!rule) { return true; }
      var length = charLength(field.value.trim());
      var ok = length >= rule.min && length <= rule.max;
      var errorEl = document.getElementById(field.id + '-error');
      if (ok) {
        field.removeAttribute('aria-invalid');
        if (errorEl) { showMessage(errorEl, null); }
      } else {
        field.setAttribute('aria-invalid', 'true');
        if (errorEl) { showMessage(errorEl, rule.key); }
      }
      return ok;
    };

    Object.keys(RULES).forEach(function (name) {
      var field = form.elements[name];
      if (!field) { return; }
      field.addEventListener('blur', function () {
        if (field.value.trim() !== '' || field.getAttribute('aria-invalid') === 'true') { validateField(field); }
      });
      field.addEventListener('input', function () {
        if (field.getAttribute('aria-invalid') === 'true') { validateField(field); }
      });
    });

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var firstInvalid = null;
      Object.keys(RULES).forEach(function (name) {
        var field = form.elements[name];
        if (field && !validateField(field) && !firstInvalid) { firstInvalid = field; }
      });

      statusLink.hidden = true;

      if (firstInvalid) {
        statusBox.classList.add('is-error');
        showMessage(statusText, 'form.err.summary');
        firstInvalid.focus();
        return;
      }

      var name = form.elements.name.value.trim();
      var subject = form.elements.subject.value.trim();
      var message = form.elements.message.value.trim();

      var params = new URLSearchParams();
      params.set('title', subject);
      params.set('body', message + '\n\n— ' + name);
      /* The issue URL is written once, in the fallback link's href in index.html (R-08). */
      var issueUrl = statusLink.getAttribute('data-issue-url') || statusLink.getAttribute('href');
      var url = issueUrl.split('?')[0] + '?' + params.toString();

      if (url.length > MAX_URL_LENGTH) {
        statusBox.classList.add('is-error');
        showMessage(statusText, 'form.err.tooLong');
        form.elements.message.focus();
        return;
      }

      /* The fallback link opens the same URL; clicking it programmatically keeps
         target="_blank" and rel="noopener noreferrer". */
      statusLink.setAttribute('href', url);
      statusLink.hidden = false;
      statusBox.classList.remove('is-error');
      showMessage(statusText, 'form.ok');
      statusLink.click();
    });
  }

  /* ---------- Start ---------- */
  setLanguage(detectLanguage(), { initial: true });
})();
