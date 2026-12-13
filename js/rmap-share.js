/* Share menu for the research map at /tree (and any <details class="rmap-share">). Copied from the web3 site's js/mks-share.js.
   Loaded site-wide through config.json "head" (script tags do not run in .md pages). The menu works without it
   (share links only); with it: copy link, copy image, download image, and the phone's own share sheet. */
(function () {
  if (window.__rmapShare) return;
  window.__rmapShare = true;
  var html = document.documentElement;
  html.setAttribute('data-rmap-js', '');
  try {
    if (navigator.canShare && matchMedia('(pointer: coarse)').matches &&
        navigator.canShare({ files: [new File([''], 'a.png', { type: 'image/png' })] })) html.setAttribute('data-rmap-native', '');
  } catch (e) {}

  function closeAll(except) {
    document.querySelectorAll('details.rmap-share[open]').forEach(function (d) { if (d !== except) d.removeAttribute('open'); });
  }
  function png(url) {
    return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.blob(); })
      .then(function (b) { return b.type === 'image/png' ? b : new Blob([b], { type: 'image/png' }); });
  }
  function flash(btn, text) {
    var label = btn.querySelector('span');
    if (!label) return;
    var was = label.getAttribute('data-was') || label.textContent;
    label.setAttribute('data-was', was);
    label.textContent = text;
    btn.classList.add('is-done');
    setTimeout(function () {
      label.textContent = was; btn.classList.remove('is-done');
      var d = btn.closest('details'); if (d) d.removeAttribute('open');
    }, 1400);
  }
  function download(url, name) {
    return png(url).then(function (b) {
      var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name || 'image.png';
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    });
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('.rmap-share [data-act]');
    var inside = e.target.closest && e.target.closest('details.rmap-share');
    closeAll(inside);
    if (!btn) return;
    e.preventDefault();
    var d = btn.closest('details.rmap-share');
    var url = d.getAttribute('data-url') || location.href;
    var img = d.getAttribute('data-img');
    var name = d.getAttribute('data-name') || 'image.png';
    var act = btn.getAttribute('data-act');
    if (act === 'copy-link') {
      navigator.clipboard.writeText(url).then(function () { flash(btn, 'Link copied'); }, function () { flash(btn, 'Could not copy'); });
    } else if (act === 'copy-image') {
      try {
        navigator.clipboard.write([new ClipboardItem({ 'image/png': png(img) })])
          .then(function () { flash(btn, 'Image copied'); }, function () { download(img, name).then(function () { flash(btn, 'Downloaded instead'); }); });
      } catch (err) { download(img, name).then(function () { flash(btn, 'Downloaded instead'); }); }
    } else if (act === 'download') {
      download(img, name).then(function () { flash(btn, 'Downloaded'); }, function () { window.open(img, '_blank', 'noopener'); });
    } else if (act === 'native') {
      png(img).then(function (b) {
        return navigator.share({ files: [new File([b], name, { type: 'image/png' })], title: d.getAttribute('data-title') || document.title, text: d.getAttribute('data-text') || '', url: url });
      }).catch(function () {});
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(null); });
})();
