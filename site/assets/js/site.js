/* KwaziThina Publishers: small enhancements. Every page still works without this file. */
(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.add('js');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce) root.classList.add('motion');
  var hasIO = 'IntersectionObserver' in window;

  var WHATSAPP = '27614461891';
  var EMAIL = 'info@kwazithina.co.za';

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function safeUrl(u) {
    u = String(u || '').trim();
    return /^(https:\/\/|\/(?!\/))/.test(u) ? u : '';
  }
  function parseDate(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})/.exec(s || '');
    return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null;
  }
  function icon(name) {
    var P = {
      'arrow-right': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
      'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
      'chev-left': '<path d="m15 18-6-6 6-6"/>',
      'chev-right': '<path d="m9 18 6-6-6-6"/>',
      'cart': '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
      'msg': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
      'out': '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'
    };
    return '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + (P[name] || '') + '</svg>';
  }

  /* Photo slots: hide the "photo goes here" label once the real photo loads */
  Array.prototype.forEach.call(document.querySelectorAll('[data-img]'), function (el) {
    var src = el.getAttribute('data-img');
    if (!src) return;
    var im = new Image();
    im.onload = function () { el.classList.add('has-img'); };
    im.src = src;
  });

  /* Reveal on scroll */
  if (!reduce && hasIO) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    Array.prototype.forEach.call(document.querySelectorAll('[data-rv]'), function (el) { io.observe(el); });
  } else {
    Array.prototype.forEach.call(document.querySelectorAll('[data-rv]'), function (el) { el.classList.add('in'); });
  }

  /* Menus: the phone menu and the Literary Development drop-down close after a choice, a tap elsewhere, or Escape */
  var menus = document.querySelectorAll('details.mob, details.dd');
  Array.prototype.forEach.call(menus, function (m) {
    m.addEventListener('click', function (e) { if (e.target.closest('a')) m.removeAttribute('open'); });
    m.addEventListener('toggle', function () {
      if (!m.open) return;
      Array.prototype.forEach.call(menus, function (o) { if (o !== m) o.removeAttribute('open'); });
    });
  });
  document.addEventListener('click', function (e) {
    Array.prototype.forEach.call(menus, function (m) { if (m.open && !m.contains(e.target)) m.removeAttribute('open'); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    Array.prototype.forEach.call(menus, function (m) {
      if (m.open) { m.removeAttribute('open'); var s = m.querySelector('summary'); if (s) s.focus(); }
    });
  });

  /* On-page section links: highlight the section you are reading */
  var opn = document.querySelector('.on-page-nav');
  if (opn && hasIO) {
    var links = opn.querySelectorAll('a[href^="#"]');
    var byId = {};
    Array.prototype.forEach.call(links, function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var here = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        Array.prototype.forEach.call(links, function (a) { a.classList.remove('is-here'); });
        var a = byId[e.target.id];
        if (a) { a.classList.add('is-here'); if (a.scrollIntoView && opn.scrollWidth > opn.clientWidth) a.parentNode.scrollLeft = a.offsetLeft - 20; }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(byId).forEach(function (id) { var s = document.getElementById(id); if (s) here.observe(s); });
  }

  /* The publishing journey: swipe the steps, or drag the progress bar */
  Array.prototype.forEach.call(document.querySelectorAll('[data-journey]'), function (box) {
    var track = box.querySelector('.step-track');
    var range = box.querySelector('.step-range');
    var items = box.querySelectorAll('.step-outline li');
    var panels = track.children;
    function mark(i) {
      range.value = i;
      range.style.setProperty('--fill', (i / (panels.length - 1) * 100) + '%');
      range.setAttribute('aria-valuetext', 'Step ' + (i + 1) + ' of ' + panels.length);
      Array.prototype.forEach.call(items, function (li, j) { li.classList.toggle('on', j === i); });
    }
    function go(i) { track.scrollTo({ left: panels[i].offsetLeft - panels[0].offsetLeft, behavior: 'smooth' }); mark(i); }
    var timer;
    track.addEventListener('scroll', function () {
      clearTimeout(timer);
      timer = setTimeout(function () { mark(Math.round(track.scrollLeft / (panels[0].offsetWidth + 24))); }, 90);
    }, { passive: true });
    range.addEventListener('input', function () { go(+range.value); });
    Array.prototype.forEach.call(items, function (li, i) { li.addEventListener('click', function () { go(i); }); });
    mark(0);
  });

  /* Filters on the books and news pages. Every item is already on the page, so without JavaScript all of them show. */
  Array.prototype.forEach.call(document.querySelectorAll('[data-filter-for]'), function (bar) {
    var list = document.getElementById(bar.getAttribute('data-filter-for'));
    if (!list) return;
    bar.hidden = false;
    var chips = bar.querySelectorAll('.chip');
    var items = list.querySelectorAll('[data-tags]');
    var count = bar.querySelector('.shelf-count');
    var noun = list.id === 'shelf' ? ['book', 'books'] : ['story', 'stories'];
    function run(want) {
      var n = 0;
      Array.prototype.forEach.call(items, function (it) {
        var tags = (' ' + it.getAttribute('data-tags') + ' ');
        var on = want === 'all' || tags.indexOf(' ' + want + ' ') > -1;
        it.classList.toggle('is-off', !on);
        if (on) n++;
      });
      if (count) count.textContent = n + ' ' + (n === 1 ? noun[0] : noun[1]);
    }
    Array.prototype.forEach.call(chips, function (c) {
      c.addEventListener('click', function () {
        Array.prototype.forEach.call(chips, function (o) { o.setAttribute('aria-pressed', o === c ? 'true' : 'false'); });
        run(c.getAttribute('data-filter'));
      });
    });
    run('all');
  });

  /* Events: hide any date that has passed since the page was built */
  var today = new Date(); today.setHours(0, 0, 0, 0);
  Array.prototype.forEach.call(document.querySelectorAll('.event[data-date]'), function (ev) {
    var d = parseDate(ev.getAttribute('data-date'));
    if (d && d < today) ev.hidden = true;
  });

  /* Gallery: photos open large in a viewer. Without JavaScript the link opens the photo itself. */
  var lbLinks = document.querySelectorAll('a[data-lb]');
  if (lbLinks.length && typeof HTMLDialogElement === 'function') {
    var all = Array.prototype.map.call(lbLinks, function (a) { return { src: a.getAttribute('href'), cap: a.getAttribute('data-cap') || '' }; });
    Array.prototype.forEach.call(lbLinks, function (a, start) {
      a.addEventListener('click', function (ev) {
        ev.preventDefault();
        var n = start;
        var d = document.createElement('dialog');
        d.className = 'viewer';
        d.setAttribute('aria-label', 'Photo viewer');
        d.innerHTML = '<div class="viewer-in"><figure><img alt=""><figcaption></figcaption></figure></div>' +
          '<button type="button" class="v-close" aria-label="Close">' + icon('x') + '</button>' +
          '<button type="button" class="v-prev" aria-label="Previous photo">' + icon('chev-left') + '</button>' +
          '<button type="button" class="v-next" aria-label="Next photo">' + icon('chev-right') + '</button>';
        var img = d.querySelector('img'), cap = d.querySelector('figcaption');
        function go(k) { n = (k + all.length) % all.length; img.src = all[n].src; img.alt = all[n].cap; cap.textContent = all[n].cap; }
        d.querySelector('.v-close').addEventListener('click', function () { d.close(); });
        d.querySelector('.v-prev').addEventListener('click', function () { go(n - 1); });
        d.querySelector('.v-next').addEventListener('click', function () { go(n + 1); });
        d.addEventListener('keydown', function (k) { if (k.key === 'ArrowLeft') go(n - 1); if (k.key === 'ArrowRight') go(n + 1); });
        d.addEventListener('click', function (k) { if (k.target === d || k.target.classList.contains('viewer-in')) d.close(); });
        d.addEventListener('close', function () { d.remove(); a.focus(); });
        document.body.appendChild(d);
        go(n);
        d.showModal();
      });
    });
  }

  /* News pages: copy the link */
  var copyBtn = document.querySelector('.copy-link');
  if (copyBtn && navigator.clipboard) {
    copyBtn.hidden = false;
    copyBtn.addEventListener('click', function () {
      navigator.clipboard.writeText(copyBtn.getAttribute('data-url')).then(function () { copyBtn.textContent = 'Link copied'; });
    });
  }

  /* Forms: arriving with ?topic=... picks that topic; messages send in the background with a clear reply on screen */
  Array.prototype.forEach.call(document.querySelectorAll('form.contact-form'), function (form) {
    var topic = form.querySelector('select[name="topic"]');
    if (topic && window.URLSearchParams) {
      var want = new URLSearchParams(location.search).get('topic');
      if (want) for (var t = 0; t < topic.options.length; t++) if (topic.options[t].value === want) topic.selectedIndex = t;
    }
    var status = form.querySelector('.form-status');
    var btn = form.querySelector('button[type="submit"]');
    var say = function (m) { if (status) status.textContent = m; };
    var fail = 'Sorry, the message did not send. Please email ' + EMAIL + ' or WhatsApp +27 61 446 1891.';
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var data = new FormData(form);
      if (data.get('botcheck')) return;
      var label = topic ? topic.options[topic.selectedIndex].text : String(data.get('topic') || 'General enquiries');
      var subject = 'Website enquiry: ' + label;
      data.set('subject', subject);
      data.set('topic', label);
      data.delete('redirect');
      var key = String(data.get('access_key') || '');
      if (!key || key.indexOf('WEB3FORMS') === 0) {
        var lines = [];
        data.forEach(function (v, k) { if (['access_key', 'from_name', 'botcheck', 'subject'].indexOf(k) < 0 && v) lines.push(k.replace(/_/g, ' ') + ': ' + v); });
        location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
        return;
      }
      btn.disabled = true;
      say('Sending...');
      fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body: data })
        .then(function (r) { return r.json().catch(function () { return {}; }); })
        .then(function (res) {
          if (res && res.success) { form.reset(); say('Thank you. Your message about "' + label + '" has been sent. We reply within two working days.'); }
          else say(fail);
        })
        .catch(function () { say(fail); })
        .then(function () { btn.disabled = false; });
    });
  });

  var y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
})();

// Motto types itself out when it scrolls into view
(function () {
  var line = document.querySelector('.motto-line');
  if (!line || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var out = line.querySelector('.motto-typed'), text = line.getAttribute('data-type'), i = 0;
  out.textContent = '';
  var io = new IntersectionObserver(function (seen) {
    if (!seen[0].isIntersecting) return;
    io.disconnect();
    line.classList.add('typing');
    (function next() {
      out.textContent = text.slice(0, ++i);
      if (i < text.length) setTimeout(next, 75);
    })();
  }, { threshold: 1, rootMargin: '0px 0px -12% 0px' });
  io.observe(line);
})();
