// Click a gallery photo to see it larger. Esc or the Close button closes it.
(function () {
  var dlg = document.createElement('dialog');
  dlg.className = 'lb';
  dlg.innerHTML = '<button type="button">Close</button><img alt=""><p></p>';
  document.body.appendChild(dlg);
  var img = dlg.querySelector('img'), cap = dlg.querySelector('p');
  dlg.querySelector('button').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  document.querySelectorAll('button.zoom').forEach(function (b) {
    b.addEventListener('click', function () {
      var i = b.querySelector('img');
      img.src = i.src; img.alt = i.alt;
      var fc = b.closest('figure').querySelector('figcaption');
      cap.textContent = fc ? fc.textContent : '';
      dlg.showModal();
    });
  });
})();

// Hero videos try to start with sound. Browsers often block that until the visitor
// has clicked something on the site, so fall back to muted with a "Turn sound on" button.
(function () {
  document.querySelectorAll('.hero video').forEach(function (v) {
    if (v.hasAttribute('data-silent')) { v.play().catch(function () {}); return; }
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'sound'; btn.textContent = 'Turn sound on'; btn.hidden = true;
    v.parentNode.appendChild(btn);
    btn.addEventListener('click', function () { v.muted = false; btn.hidden = true; if (v.paused) v.play(); });
    v.addEventListener('volumechange', function () { if (!v.muted) btn.hidden = true; });
    v.muted = false;
    var p = v.play();
    if (p && p.catch) p.catch(function () {
      v.muted = true; btn.hidden = false;
      v.play().catch(function () {});
    });
  });
})();

// Highlight the section being read, in the sidebar list and the "Jump to" bar.
(function () {
  var secs = Array.prototype.slice.call(document.querySelectorAll('.sec[id]'));
  if (!secs.length) return;
  var links = Array.prototype.slice.call(document.querySelectorAll('.toc a, .jump a'));
  var bar = document.querySelector('.jump');
  var current = null;
  function update() {
    var line = window.innerHeight * 0.3, id = null;
    secs.forEach(function (s) { if (s.getBoundingClientRect().top <= line) id = s.id; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) id = secs[secs.length - 1].id;
    if (id === current) return;
    current = id;
    links.forEach(function (a) {
      var on = a.getAttribute('href') === '#' + id;
      a.classList.toggle('on', on);
      if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
      if (on && bar && bar.contains(a) && bar.scrollWidth > bar.clientWidth) {
        bar.scrollLeft = a.offsetLeft - bar.clientWidth / 2 + a.offsetWidth / 2;
      }
    });
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; update(); }); }
  }, { passive: true });
  update();
})();
