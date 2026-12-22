/* Interaction events: WhatsApp, email, phone, catalogue download, drawing upload.
   gtag.js is loaded lazily on the first user intent (pointer/key/scroll) or on the
   first tracked click, so it costs nothing in the page-load critical path.
   Events are queued in the GTM dataLayer and delivered when gtag.js arrives. */
(function () {
  var GA4_ID = 'G-J3QZHZ6D67';
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  var started = false;
  function start() {
    if (started) return;
    started = true;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA4_ID;
    document.head.appendChild(s);
    gtag('js', new Date());
    gtag('config', GA4_ID, { send_page_view: false });
  }
  ['pointerdown', 'keydown', 'touchstart', 'scroll'].forEach(function (ev) {
    window.addEventListener(ev, start, { once: true, passive: true, capture: true });
  });
  function send(name, params) {
    start();
    var p = params || {};
    gtag('event', name, p);
    if (window.dataLayer && window.dataLayer.push) {
      var d = { event: name };
      for (var k in p) { if (Object.prototype.hasOwnProperty.call(p, k)) d[k] = p[k]; }
      window.dataLayer.push(d);
    }
  }
  document.addEventListener('click', function (e) {
    var el = e.target;
    while (el && el !== document && !(el.tagName && el.tagName.toLowerCase() === 'a')) { el = el.parentNode; }
    if (!el || el === document) return;
    var href = el.getAttribute('href') || '';
    if (/wa\.me|api\.whatsapp\.com|whatsapp:/i.test(href)) {
      send('click_whatsapp', { link_url: href, link_location: location.pathname });
    } else if (/^mailto:/i.test(href)) {
      send('click_email', { link_url: href, link_location: location.pathname });
    } else if (/^tel:/i.test(href)) {
      send('click_phone', { link_url: href, link_location: location.pathname });
    } else if (/\.pdf(\?|$)/i.test(href) && /catalog|brochure|download/i.test(href)) {
      send('download_catalog', { link_url: href, link_location: location.pathname });
    }
  }, true);
  document.addEventListener('change', function (e) {
    var t = e.target;
    if (t && t.type === 'file') {
      send('upload_drawing', { field_name: t.name || 'file', link_location: location.pathname });
    }
  }, true);
})();
