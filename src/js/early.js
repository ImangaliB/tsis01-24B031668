/* Runs before the stylesheet paints: marks that JavaScript is available so the
   mobile menu starts collapsed without a flash (review finding R-07).
   External file because the Content-Security-Policy forbids inline scripts. */
document.documentElement.classList.add('js');
