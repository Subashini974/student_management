// ===== Add shadow when scrolling =====
document.addEventListener("scroll", () => {
  const nav = document.querySelector(".navbar");
  if (window.scrollY > 10) {
    nav.classList.add("scrolled");
  } else {
    nav.classList.remove("scrolled");
  }
});

// ===== Auto–close mobile menu when a link is clicked =====
document.addEventListener("DOMContentLoaded", function () {
  const navbar      = document.getElementById("mainNavbar");
  const collapse    = new bootstrap.Collapse(navbar, { toggle: false });

  document.querySelectorAll(".navbar-nav .nav-link").forEach(function (link) {
    link.addEventListener("click", function () {
      // close only if menu is actually open
      if (navbar.classList.contains("show")) {
        collapse.hide();
      }
    });
  });

});

// document.querySelectorAll('.navbar-nav .nav-link:not(.dropdown-toggle)').forEach(function(navLink){
//   navLink.addEventListener('click', function () {
//     var navbar = document.getElementById('mainNavbar');
//     var bsCollapse = bootstrap.Collapse.getInstance(navbar);
//     if (bsCollapse) {
//       bsCollapse.hide();
//     }
//   });
// });



