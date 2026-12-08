/* ==========================================================================
   LAND CLEARING GASTONIA — shared site script
   - Desktop Mega Menu (150ms hover intent, click, Esc, focusout, outside click)
   - Mobile Slide-Over Drawer (Main Menu + 4 Sub-Panels, focus trap, scroll lock, inert)
   - QA query parameters (?mega=1, ?drawer=1|land|forestry|brush|areas)
   - Estimate Form submission handler (JSON POST or mailto fallback + honeypot)
   - Scroll reveal animation (IntersectionObserver, respects prefers-reduced-motion)
   ========================================================================== */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var html = document.documentElement;

  // ---------- Mega menu ----------
  var megaItem = document.querySelector('[data-nav-mega-item]');
  var megaBtn = $('nav-mega-trigger'), mega = $('nav-mega'), hoverT = null;
  function setMega(open) {
    if (!megaBtn || !mega) return;
    clearTimeout(hoverT);
    megaBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    mega.hidden = !open;
  }
  if (megaItem && megaBtn && mega) {
    megaItem.addEventListener('mouseenter', function () {
      clearTimeout(hoverT);
      hoverT = setTimeout(function () { setMega(true); }, 150);
    });
    megaItem.addEventListener('mouseleave', function () {
      clearTimeout(hoverT);
      hoverT = setTimeout(function () { setMega(false); }, 150);
    });
    megaBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      setMega(megaBtn.getAttribute('aria-expanded') !== 'true');
    });
    megaItem.addEventListener('focusout', function (e) {
      if (!megaItem.contains(e.relatedTarget)) setMega(false);
    });
    mega.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { setMega(false); });
    });
    document.addEventListener('click', function (e) {
      if (!megaItem.contains(e.target)) setMega(false);
    });
  }

  // ---------- Mobile drawer ----------
  var toggle = $('nav-drawer-toggle'), drawer = $('nav-drawer'), main = $('nav-drawer-main');
  var back = $('nav-drawer-back'), title = $('nav-drawer-title'), closeBtn = $('nav-drawer-close');
  var lastRow = null;

  function focusables(root) {
    if (!root) return [];
    return Array.prototype.filter.call(
      root.querySelectorAll('a[href], button:not([disabled])'),
      function (el) { return el.offsetParent !== null; }
    );
  }

  function showPanel(id) {
    if (!drawer || !main) return;
    var panels = drawer.querySelectorAll('[data-nav-subpanel]');
    var rows = drawer.querySelectorAll('[data-nav-panel]');
    var target = id ? $(id) : null;
    main.hidden = !!target;
    panels.forEach(function (p) { p.hidden = p !== target; });
    rows.forEach(function (r) {
      r.setAttribute('aria-expanded', target && r.getAttribute('data-nav-panel') === id ? 'true' : 'false');
    });
    if (back) back.hidden = !target;
    if (title) title.hidden = !!target;
    drawer.scrollTop = 0;
    var f = focusables(target || main)[0];
    if (target && f) f.focus();
    else if (!target && lastRow) { lastRow.focus(); lastRow = null; }
  }

  function setInert(on) {
    // Everything outside the drawer (incl. the topbar + mobile sticky bar <aside>s) leaves the tab order
    ['main', 'footer', '.site-topbar', '.mobile-sticky-cta'].forEach(function (sel) {
      var el = document.querySelector(sel);
      if (el) {
        if (on) el.setAttribute('inert', '');
        else el.removeAttribute('inert');
      }
    });
  }

  // The header's height varies (topbar shown/hidden, logo size, page scrolled or not), so the
  // CSS calc(100dvh - 96px) fallback can leave a strip of page showing under the drawer.
  // Size it to exactly fill the space between its top edge and the bottom of the viewport.
  function sizeDrawer() {
    if (!drawer || !drawer.hasAttribute('data-open')) return;
    var vh = window.visualViewport ? window.visualViewport.height : window.innerHeight;
    var top = drawer.getBoundingClientRect().top;
    drawer.style.height = Math.max(0, Math.round(vh - top)) + 'px';
  }

  function setDrawer(open, returnFocus) {
    if (!toggle || !drawer) return;
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    drawer.toggleAttribute('data-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
    html.toggleAttribute('data-nav-open', open);
    setInert(open);
    if (open) sizeDrawer();
    else drawer.style.height = '';
    if (open) {
      showPanel(null);
      var f = focusables(main)[0];
      if (f) f.focus();
    } else {
      lastRow = null;
      showPanel(null);
      if (returnFocus) toggle.focus();
    }
  }

  var isOpen = function () { return drawer && drawer.hasAttribute('data-open'); };

  if (toggle && drawer && main) {
    toggle.addEventListener('click', function (e) {
      e.stopPropagation();
      setDrawer(!isOpen(), false);
    });
    if (closeBtn) {
      closeBtn.addEventListener('click', function (e) {
        e.stopPropagation();
        setDrawer(false, true);
      });
    }
    if (back) {
      back.addEventListener('click', function (e) {
        e.stopPropagation();
        showPanel(null);
      });
    }
    drawer.querySelectorAll('[data-nav-panel]').forEach(function (row) {
      row.addEventListener('click', function (e) {
        e.stopPropagation();
        lastRow = row;
        showPanel(row.getAttribute('data-nav-panel'));
      });
    });
    drawer.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { setDrawer(false, false); });
    });
    document.addEventListener('click', function (e) {
      if (isOpen() && !drawer.contains(e.target) && !toggle.contains(e.target)) {
        setDrawer(false, false);
      }
    });
    drawer.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var f = focusables(drawer);
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    });
  }

  // ---------- Global Esc & Breakpoint watcher ----------
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' && e.key !== 'Esc') return;
    if (megaBtn && megaBtn.getAttribute('aria-expanded') === 'true') {
      setMega(false);
      megaBtn.focus();
    }
    if (isOpen()) setDrawer(false, true);
  });

  var mq = window.matchMedia('(max-width: 1024px)');
  (mq.addEventListener ? mq.addEventListener.bind(mq, 'change') : mq.addListener.bind(mq))(function () {
    setMega(false);
    if (isOpen()) setDrawer(false, false);
  });

  // Keep the open drawer flush with the viewport bottom (rotation, mobile URL bar show/hide)
  window.addEventListener('resize', sizeDrawer);
  if (window.visualViewport) window.visualViewport.addEventListener('resize', sizeDrawer);

  // ---------- QA query params ----------
  var q = location.search;
  if (q.indexOf('mega=1') !== -1) setMega(true);
  var m = q.match(/drawer=(1|land|forestry|brush|areas)/);
  if (m) {
    setDrawer(true, false);
    if (m[1] !== '1') showPanel('nav-panel-' + m[1]);
  }

  // ---------- Estimate Forms ----------
  var FORM_EMAIL = 'patrick@landclearinggastonia.com';
  var HONEYPOT = '_gotcha';

  function formToObject(form) {
    var data = {};
    new FormData(form).forEach(function (v, k) {
      if (k !== HONEYPOT) data[k] = v;
    });
    var sel = form.querySelector('select[name="service"]');
    data.page = document.title;
    data.page_url = location.href.split('#')[0];
    if (sel && sel.options[sel.selectedIndex]) {
      data.subject = 'Estimate request: ' + sel.options[sel.selectedIndex].text + ' (' + document.title.split('|')[0].trim() + ')';
      data._subject = data.subject;
    }
    return data;
  }

  document.querySelectorAll('form[data-estimate-form]').forEach(function (form) {
    var card = form.closest('.form-card') || form.parentElement;
    var errorBox = card.querySelector('.form-card__error');
    var success = card.querySelector('.form-card__success');
    var btn = form.querySelector('button[type="submit"]');
    var btnOrigText = btn ? btn.textContent : '';
    var endpoint = (form.getAttribute('action') || '').trim();

    function showSuccess() {
      card.classList.add('is-sent');
      if (success) {
        success.hidden = false;
        success.setAttribute('tabindex', '-1');
        success.focus();
      }
    }
    function showError() {
      if (errorBox) errorBox.hidden = false;
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (errorBox) errorBox.hidden = true;
      var hp = form.querySelector('[name="' + HONEYPOT + '"]');
      if (hp && hp.value) {
        showSuccess();
        return;
      }

      var data = formToObject(form);

      if (!endpoint) {
        var body = Object.keys(data).filter(function (k) { return k !== 'subject' && k !== '_subject'; })
          .map(function (k) { return k + ': ' + data[k]; }).join('\n');
        window.location.href = 'mailto:' + FORM_EMAIL +
          '?subject=' + encodeURIComponent(data.subject || 'Free Estimate Request — Land Clearing Gastonia') +
          '&body=' + encodeURIComponent(body);
        showSuccess();
        return;
      }

      if (btn) {
        btn.disabled = true;
        btn.setAttribute('aria-busy', 'true');
        btn.textContent = 'Sending Request\u2026';
      }
      fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json().catch(function () { return {}; });
      }).then(function (json) {
        if (json && json.status && json.status !== 'success') throw new Error(json.message || 'Rejected');
        showSuccess();
      }).catch(function () {
        showError();
      }).then(function () {
        if (btn) {
          btn.disabled = false;
          btn.removeAttribute('aria-busy');
          btn.textContent = btnOrigText;
        }
      });
    });
  });

  // ---------- Scroll reveal (subtle fade-up; skipped for reduced motion) ----------
  var REVEAL_SEL = 'main .section-head, .silo-card, .flora-card, .area-card, .svc-step, .svc-reason, ' +
    '.svc-group, .price-card, .section .form-card, .svc-figure, .svc-callout, .photo-band__inner, .svc-faq';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('is-visible');
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    document.querySelectorAll(REVEAL_SEL).forEach(function (el) {
      if (el.closest('.svc-hero')) return;
      var sibs = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.transitionDelay = Math.min(sibs, 4) * 70 + 'ms';
      el.classList.add('reveal');
      io.observe(el);
    });
  } else {
    html.classList.remove('js');
  }
})();
