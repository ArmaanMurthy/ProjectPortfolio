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
