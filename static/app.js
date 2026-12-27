/* Progressive enhancement: every page stays fully readable without this file. */
(function () {
  "use strict";
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var all = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };

  // reading progress bar
  var bar = document.body.appendChild(document.createElement("div"));
  bar.className = "scroll-progress";
  function progress() {
    var max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = "scaleX(" + (max > 0 ? scrollY / max : 0) + ")";
  }
  addEventListener("scroll", progress, { passive: true });
  progress();

  // gallery arrows
  all(".shots-scroll").forEach(function (row) {
    var nav = document.createElement("div");
    nav.className = "shot-nav";
    [["Previous images", "←", -1], ["Next images", "→", 1]].forEach(function (d) {
      var b = nav.appendChild(document.createElement("button"));
      b.type = "button";
      b.setAttribute("aria-label", d[0]);
      b.textContent = d[1];
      b.onclick = function () { row.scrollBy({ left: d[2] * row.clientWidth * 0.8, behavior: calm ? "auto" : "smooth" }); };
    });
    row.parentNode.insertBefore(nav, row.nextSibling);
  });

  // pointer spotlight on cards
  if (fine) all(".app-card, #details .card").forEach(function (c) {
    c.classList.add("spot");
    c.addEventListener("pointermove", function (e) {
      var r = c.getBoundingClientRect();
      c.style.setProperty("--x", e.clientX - r.left + "px");
      c.style.setProperty("--y", e.clientY - r.top + "px");
    });
  });

  if (calm || !("IntersectionObserver" in window)) return;

  // reveal blocks as they scroll into view; only those still below the fold are hidden
  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add("in");
      seen.unobserve(e.target);
    });
  }, { rootMargin: "0px 0px -8% 0px" });
  all(".exp-card, .comp-card, .app-card-wrapper, #details .card, #details h2, .shots-container, #download").forEach(function (el) {
    if (el.getBoundingClientRect().top > innerHeight) { el.classList.add("reveal"); seen.observe(el); }
  });

  // count up the headline numbers, ending on the exact original text
  all(".stat-value").forEach(function (el) {
    var text = el.textContent, m = text.match(/^(\D*)(\d+(?:\.\d+)?)(.*)$/);
    if (!m) return;
    var places = (m[2].split(".")[1] || "").length, start = null;
    requestAnimationFrame(function step(t) {
      start = start || t;
      var k = Math.min((t - start) / 1200, 1);
      el.textContent = k === 1 ? text : m[1] + (m[2] * (1 - Math.pow(1 - k, 3))).toFixed(places) + m[3];
      if (k < 1) requestAnimationFrame(step);
    });
  });
})();
