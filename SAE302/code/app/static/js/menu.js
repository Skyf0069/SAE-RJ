document.addEventListener("DOMContentLoaded", function () {
  var b = document.getElementById("mobile-menu-icon");
  var n = document.getElementById("main-nav");
  if (!b || !n) return;
  b.addEventListener("click", function () {
    var open = n.classList.toggle("ouvert");
    b.setAttribute("aria-expanded", open ? "true" : "false");
  });
});
