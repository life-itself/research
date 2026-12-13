/* tree-share.js: logos and a share menu for a tree-render SVG shown inline on a page.
   Markup: see README.md. For each <figure class="tr-figure">:
   - places .tr-credit (logos, share icon) at the left edge of the root label, sitting on the baseline of the
     tree's last line, measured from the SVG itself, so it works for any tree and style and stays put when resized;
   - runs the menu in <details class="tr-share">: copy link, copy image, download image, the phone's share sheet.
   Without this script the share links still work and the credit sits under the tree. */
(function () {
  if (window.__trShare) return;
  window.__trShare = true;
  var html = document.documentElement;
  html.setAttribute('data-tr-js', '');
  try {
    if (navigator.canShare && matchMedia('(pointer: coarse)').matches &&
        navigator.canShare({ files: [new File([''], 'a.png', { type: 'image/png' })] })) html.setAttribute('data-tr-native', '');
  } catch (e) {}

  function place(fig) {
    var svg = fig.querySelector('svg'), credit = fig.querySelector('.tr-credit');
    if (!svg || !credit) return;
    var texts = Array.prototype.slice.call(svg.querySelectorAll('text'));
    if (!texts.length) return;
    var R = svg.getBoundingClientRect();
    if (!R.width || !R.height) return;
    var size = function (t) { return parseFloat(getComputedStyle(t).fontSize) || 0; };
    var max = Math.max.apply(null, texts.map(size));
    var root = texts.filter(function (t) { return size(t) === max; });
    var left = Math.min.apply(null, root.map(function (t) { return t.getBoundingClientRect().left; })) - R.left;
    var last = texts.reduce(function (a, t) { return t.getBoundingClientRect().bottom > a.getBoundingClientRect().bottom ? t : a; });
    var p = svg.createSVGPoint(); p.x = +last.getAttribute('x') || 0; p.y = +last.getAttribute('y') || 0;
    var base = p.matrixTransform(last.getScreenCTM()).y - R.top;
    credit.style.left = (left / R.width * 100).toFixed(3) + '%';
    credit.style.bottom = ((R.height - base) / R.height * 100).toFixed(3) + '%';
    fig.classList.add('is-placed');
  }
  function placeAll() { document.querySelectorAll('.tr-figure').forEach(place); }
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(placeAll);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', placeAll); else placeAll();

  function closeAll(except) {
    document.querySelectorAll('details.tr-share[open]').forEach(function (d) { if (d !== except) d.removeAttribute('open'); });
  }
  function png(url) {
    return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.blob(); })
      .then(function (b) { return b.type === 'image/png' ? b : new Blob([b], { type: 'image/png' }); });
  }
  function flash(btn, text) {
    var label = btn.querySelector('span'); if (!label) return;
    var was = label.getAttribute('data-was') || label.textContent;
    label.setAttribute('data-was', was); label.textContent = text; btn.classList.add('is-done');
    setTimeout(function () { label.textContent = was; btn.classList.remove('is-done'); var d = btn.closest('details'); if (d) d.removeAttribute('open'); }, 1400);
  }
  function download(url, name) {
    return png(url).then(function (b) {
      var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name;
      document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    });
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('.tr-share [data-act]');
    closeAll(e.target.closest && e.target.closest('details.tr-share'));
    if (!btn) return;
    e.preventDefault();
    var d = btn.closest('details.tr-share');
    var url = d.getAttribute('data-url') || location.href, img = d.getAttribute('data-img'), name = d.getAttribute('data-name') || 'tree.png';
    var act = btn.getAttribute('data-act');
    var fallback = function () { download(img, name).then(function () { flash(btn, 'Downloaded instead'); }); };
    if (act === 'copy-link') navigator.clipboard.writeText(url).then(function () { flash(btn, 'Link copied'); }, function () { flash(btn, 'Could not copy'); });
    else if (act === 'copy-image') { try { navigator.clipboard.write([new ClipboardItem({ 'image/png': png(img) })]).then(function () { flash(btn, 'Image copied'); }, fallback); } catch (err) { fallback(); } }
    else if (act === 'download') download(img, name).then(function () { flash(btn, 'Downloaded'); }, function () { window.open(img, '_blank', 'noopener'); });
    else if (act === 'native') png(img).then(function (b) { return navigator.share({ files: [new File([b], name, { type: 'image/png' })], title: d.getAttribute('data-title') || document.title, text: d.getAttribute('data-text') || '', url: url }); }).catch(function () {});
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(null); });
})();
