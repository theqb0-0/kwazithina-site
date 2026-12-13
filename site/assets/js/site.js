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
  function getJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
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

  /* Menus: the phone menu and the Initiatives drop-down close after a choice, a tap elsewhere, or Escape */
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

  /* The 90-day journey: one step at a time, as tabs */
  Array.prototype.forEach.call(document.querySelectorAll('[data-journey]'), function (box) {
    var btns = box.querySelectorAll('[role="tab"]');
    var panels = box.querySelectorAll('[role="tabpanel"]');
    var bar = box.querySelector('.bar i');
    function show(i, focus) {
      Array.prototype.forEach.call(btns, function (b, j) {
        b.setAttribute('aria-selected', j === i ? 'true' : 'false');
        b.tabIndex = j === i ? 0 : -1;
      });
      Array.prototype.forEach.call(panels, function (p, j) { p.hidden = j !== i; });
      if (bar) bar.style.width = ((i + 1) / btns.length * 100) + '%';
      if (focus) btns[i].focus();
    }
    Array.prototype.forEach.call(btns, function (b, i) {
      b.addEventListener('click', function () { show(i); });
      b.addEventListener('keydown', function (e) {
        var k = e.key, n = btns.length;
        if (k === 'ArrowDown' || k === 'ArrowRight') { e.preventDefault(); show((i + 1) % n, true); }
        if (k === 'ArrowUp' || k === 'ArrowLeft') { e.preventDefault(); show((i - 1 + n) % n, true); }
      });
    });
    show(0);
  });

  /* Books: read from content/books.json */
  var COLORS = ['#E4040C', '#1436CD', '#17171A', '#D99A26'];
  function money(n) { return 'R' + Number(n).toLocaleString('en-ZA'); }
  function coverHTML(b, i) {
    var img = safeUrl(b.cover);
    return '<div class="cover' + '" style="--c:' + COLORS[i % COLORS.length] + (img ? ';--img:url(\'' + esc(img) + '\')' : '') + '"' +
      (img ? ' data-img="' + esc(img) + '"' : '') + '>' +
      (b.sale_price ? '<span class="tag">On sale</span>' : '') +
      '<div class="cover-fake"><b>' + esc(b.title) + '</b><span>' + esc(b.author || 'KwaziThina Publishers') + '</span></div></div>';
  }
  function priceHTML(b) {
    if (!b.price) return '';
    return b.sale_price ? money(b.sale_price) + '<s>' + money(b.price) + '</s>' : money(b.price);
  }
  function buyHref(b) {
    var link = safeUrl(b.buy_link);
    if (link) return { href: link, label: 'Buy now', ext: true };
    var msg = 'Hello KwaziThina, I would like to order "' + b.title + '".';
    return { href: 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(msg), label: 'Order on WhatsApp', ext: true };
  }
  function probe(scope) {
    Array.prototype.forEach.call(scope.querySelectorAll('[data-img]'), function (el) {
      var im = new Image(); im.onload = function () { el.classList.add('has-img'); }; im.src = el.getAttribute('data-img');
    });
  }
  var shelf = document.querySelector('[data-books]');
  if (shelf && window.fetch) {
    getJSON('/content/books.json').then(function (books) {
      if (!Array.isArray(books)) return;
      books = books.filter(function (b) { return b && b.title; });
      var mode = shelf.getAttribute('data-books');
      var list = mode === 'featured' ? books.filter(function (b) { return b.featured; }).slice(0, 4) : books;
      if (mode === 'featured' && !list.length) list = books.slice(0, 4);
      function draw(items) {
        shelf.innerHTML = items.map(function (b) {
          var i = books.indexOf(b);
          var buy = buyHref(b);
          return '<article class="book"><button type="button" class="book-open" data-i="' + i + '" aria-label="About ' + esc(b.title) + '">' + coverHTML(b, i) + '</button>' +
            '<h3>' + esc(b.title) + '</h3>' +
            (b.author ? '<p class="by">' + esc(b.author) + '</p>' : '') +
            (b.price ? '<p class="cost">' + priceHTML(b) + '</p>' : '') +
            '<a class="btn btn-blue btn-sm" href="' + esc(buy.href) + '" target="_blank" rel="noopener">' + esc(buy.label) + '</a></article>';
        }).join('');
        probe(shelf);
        var count = document.querySelector('.shelf-count');
        if (count) count.textContent = items.length === 1 ? '1 book' : items.length + ' books';
      }
      draw(list);
      var chips = document.querySelectorAll('.shelf-tools .chip');
      Array.prototype.forEach.call(chips, function (c) {
        c.addEventListener('click', function () {
          Array.prototype.forEach.call(chips, function (o) { o.setAttribute('aria-pressed', o === c ? 'true' : 'false'); });
          var want = c.getAttribute('data-filter');
          draw(want === 'all' ? list : list.filter(function (b) { return (b.category || '') === want || (want === 'ebook' && /ebook/i.test(b.format || '')); }));
        });
      });
      shelf.addEventListener('click', function (e) {
        var btn = e.target.closest('.book-open');
        if (!btn || typeof HTMLDialogElement !== 'function') return;
        var b = books[+btn.getAttribute('data-i')];
        var buy = buyHref(b);
        var d = document.createElement('dialog');
        d.className = 'box';
        d.setAttribute('aria-labelledby', 'bk-t');
        d.innerHTML = '<button type="button" class="box-close" aria-label="Close">' + icon('x') + '</button>' +
          '<div class="box-in"><div>' + coverHTML(b, books.indexOf(b)) + '</div><div>' +
          '<h2 id="bk-t">' + esc(b.title) + '</h2>' +
          (b.author ? '<p class="by">' + esc(b.author) + '</p>' : '') +
          (b.description ? '<p>' + esc(b.description) + '</p>' : '') +
          (b.price ? '<p class="cost">' + priceHTML(b) + '</p>' : '') +
          '<div class="btns"><a class="btn btn-red" href="' + esc(buy.href) + '" target="_blank" rel="noopener">' + esc(buy.label) + icon('arrow-right') + '</a></div>' +
          '<p class="fine">' + (b.format ? esc(b.format) + '. ' : '') + 'Delivery anywhere in South Africa. Questions? <a href="/contact/">Contact us</a>.</p>' +
          '</div></div>';
        document.body.appendChild(d);
        probe(d);
        var close = function () { d.close(); };
        d.querySelector('.box-close').addEventListener('click', close);
        d.addEventListener('click', function (ev) { if (ev.target === d) close(); });
        d.addEventListener('close', function () { d.remove(); btn.focus(); });
        d.showModal();
      });
    });
  }

  /* News: read from content/news.json */
  var newsBox = document.querySelector('[data-news]');
  if (newsBox && window.fetch) {
    getJSON('/content/news.json').then(function (items) {
      if (!Array.isArray(items)) return;
      items = items.filter(function (n) { return n && n.title; }).sort(function (a, b) { return (parseDate(b.date) || 0) - (parseDate(a.date) || 0); });
      var limit = +newsBox.getAttribute('data-news') || items.length;
      var fmt = new Intl.DateTimeFormat('en-ZA', { day: 'numeric', month: 'long', year: 'numeric' });
      newsBox.innerHTML = items.slice(0, limit).map(function (n) {
        var d = parseDate(n.date);
        var link = safeUrl(n.link);
        return '<article class="news-item">' + (d ? '<time datetime="' + esc(n.date) + '">' + fmt.format(d) + '</time>' : '') +
          '<h3>' + esc(n.title) + '</h3>' + (n.summary ? '<p>' + esc(n.summary) + '</p>' : '') +
          (link ? '<a class="link-arrow" href="' + esc(link) + '"' + (/^https:/.test(link) ? ' target="_blank" rel="noopener"' : '') + '>' + esc(n.link_label || 'Read the article') + icon('arrow-right') + '</a>' : '') +
          '</article>';
      }).join('');
    });
  }

  /* Events: upcoming dates from content/events.json */
  var evBox = document.querySelector('[data-events]');
  if (evBox && window.fetch) {
    getJSON('/content/events.json').then(function (items) {
      if (!Array.isArray(items)) return;
      var today = new Date(); today.setHours(0, 0, 0, 0);
      items = items.filter(function (e) { var d = parseDate(e && e.date); return e && e.title && d && d >= today; })
        .sort(function (a, b) { return parseDate(a.date) - parseDate(b.date); });
      if (!items.length) return;
      var fmt = new Intl.DateTimeFormat('en-ZA', { day: 'numeric', month: 'long', year: 'numeric' });
      evBox.innerHTML = items.map(function (e) {
        var link = safeUrl(e.link);
        return '<article class="news-item"><time datetime="' + esc(e.date) + '">' + fmt.format(parseDate(e.date)) + (e.place ? ' · ' + esc(e.place) : '') + '</time>' +
          '<h3>' + esc(e.title) + '</h3>' + (e.details ? '<p>' + esc(e.details) + '</p>' : '') +
          (link ? '<a class="link-arrow" href="' + esc(link) + '" target="_blank" rel="noopener">Find out more' + icon('arrow-right') + '</a>' : '') + '</article>';
      }).join('');
    });
  }

  /* Gallery: albums from content/gallery.json, photos open in a viewer */
  var gal = document.querySelector('[data-gallery]');
  if (gal && window.fetch) {
    getJSON('/content/gallery.json').then(function (albums) {
      if (!Array.isArray(albums)) return;
      albums = albums.filter(function (a) { return a && a.title && Array.isArray(a.photos) && a.photos.length; });
      if (!albums.length) return;
      var all = [];
      var fmt = new Intl.DateTimeFormat('en-ZA', { month: 'long', year: 'numeric' });
      gal.innerHTML = albums.map(function (a) {
        var d = parseDate(a.date);
        var meta = [d ? fmt.format(d) : '', a.place || ''].filter(Boolean).join(' · ');
        return '<section class="album"><h2>' + esc(a.title) + '</h2>' + (meta ? '<p class="meta">' + esc(meta) + '</p>' : '<p class="meta"></p>') +
          '<div class="grid-photos">' + a.photos.map(function (p) {
            var src = safeUrl(p); if (!src) return '';
            all.push({ src: src, alt: a.title });
            return '<button type="button" data-n="' + (all.length - 1) + '" aria-label="Open photo from ' + esc(a.title) + '"><img src="' + esc(src) + '" alt="" loading="lazy"></button>';
          }).join('') + '</div></section>';
      }).join('');
      gal.addEventListener('click', function (e) {
        var b = e.target.closest('button[data-n]');
        if (!b || typeof HTMLDialogElement !== 'function') return;
        var n = +b.getAttribute('data-n');
        var d = document.createElement('dialog');
        d.className = 'viewer';
        d.setAttribute('aria-label', 'Photo viewer');
        d.innerHTML = '<div class="viewer-in"><img alt=""></div>' +
          '<button type="button" class="v-close" aria-label="Close">' + icon('x') + '</button>' +
          '<button type="button" class="v-prev" aria-label="Previous photo">' + icon('chev-left') + '</button>' +
          '<button type="button" class="v-next" aria-label="Next photo">' + icon('chev-right') + '</button>';
        var img = d.querySelector('img');
        function go(k) { n = (k + all.length) % all.length; img.src = all[n].src; img.alt = 'Photo from ' + all[n].alt; }
        d.querySelector('.v-close').addEventListener('click', function () { d.close(); });
        d.querySelector('.v-prev').addEventListener('click', function () { go(n - 1); });
        d.querySelector('.v-next').addEventListener('click', function () { go(n + 1); });
        d.addEventListener('keydown', function (ev) { if (ev.key === 'ArrowLeft') go(n - 1); if (ev.key === 'ArrowRight') go(n + 1); });
        d.addEventListener('click', function (ev) { if (ev.target === d || ev.target.classList.contains('viewer-in')) d.close(); });
        d.addEventListener('close', function () { d.remove(); b.focus(); });
        document.body.appendChild(d);
        go(n);
        d.showModal();
      });
    });
  }

  /* Contact form: arriving with ?topic=... picks that topic */
  var form = document.querySelector('form.contact-form');
  if (form) {
    var topic = form.querySelector('select[name="topic"]');
    if (topic && window.URLSearchParams) {
      var want = new URLSearchParams(location.search).get('topic');
      if (want) for (var t = 0; t < topic.options.length; t++) if (topic.options[t].value === want) topic.selectedIndex = t;
    }
    var status = form.querySelector('.form-status');
    var btn = form.querySelector('button[type="submit"]');
    var say = function (m) { if (status) status.textContent = m; };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var data = new FormData(form);
      if (data.get('botcheck')) return;
      var label = topic ? topic.options[topic.selectedIndex].text : 'General';
      var subject = 'Website message: ' + label;
      data.set('subject', subject);
      var key = String(data.get('access_key') || '');
      if (!key || key.indexOf('WEB3FORMS') === 0) {
        var body = 'Name: ' + data.get('name') + '\nEmail: ' + data.get('email') + '\nPhone: ' + (data.get('phone') || '') +
          '\nTopic: ' + label + '\n\n' + data.get('message');
        location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        return;
      }
      btn.disabled = true;
      say('Sending...');
      fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body: data })
        .then(function (r) { return r.json().catch(function () { return {}; }); })
        .then(function (res) {
          if (res && res.success) { form.reset(); say('Thank you. Your message is on its way. We will reply within two working days.'); }
          else say('Sorry, the message did not send. Please email ' + EMAIL + ' or WhatsApp +27 61 446 1891.');
        })
        .catch(function () { say('Sorry, the message did not send. Please email ' + EMAIL + ' or WhatsApp +27 61 446 1891.'); })
        .then(function () { btn.disabled = false; });
    });
  }

  var y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
})();
