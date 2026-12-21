// Home page: open a figure larger in a dialog. Without JavaScript (or without
// <dialog> support) the link simply opens the SVG on its own.
document.addEventListener('DOMContentLoaded', function () {
  var dialog = document.getElementById('fig-dialog');
  var img = document.getElementById('fig-dialog-img');
  if (!dialog || !img || typeof dialog.showModal !== 'function') return;

  document.querySelectorAll('a.fig-zoom').forEach(function (link) {
    link.addEventListener('click', function (e) {
      e.preventDefault();
      var dark = document.documentElement.getAttribute('data-theme') === 'dark';
      var shown = link.querySelector('img');
      img.src = dark && link.dataset.dark ? link.dataset.dark : link.getAttribute('href');
      img.alt = shown ? shown.alt : '';
      dialog.showModal();
      var scroller = dialog.querySelector('.fig-dialog__scroll');
      if (scroller) scroller.scrollLeft = 0;
    });
  });

  // Click on the dark backdrop closes it too (Esc and the Close button work natively).
  dialog.addEventListener('click', function (e) {
    if (e.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', function () { img.removeAttribute('src'); });
});
