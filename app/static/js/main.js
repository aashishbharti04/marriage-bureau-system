/* Marriage Bureau System — progressive enhancement.
   No framework, no build step. Everything degrades gracefully without JS. */
(function () {
  "use strict";

  /* ── Theme (light/dark) with system + localStorage preference ─────────── */
  var root = document.documentElement;
  var STORAGE_KEY = "mbs-theme";

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    var toggle = document.querySelector(".theme-toggle");
    if (toggle) toggle.setAttribute("aria-label", "Switch to " + (theme === "dark" ? "light" : "dark") + " mode");
  }

  function initTheme() {
    var stored = null;
    try { stored = localStorage.getItem(STORAGE_KEY); } catch (e) {}
    var prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    applyTheme(stored || (prefersDark ? "dark" : "light"));
  }

  function toggleTheme() {
    var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(next);
    try { localStorage.setItem(STORAGE_KEY, next); } catch (e) {}
  }

  /* ── Mobile nav ───────────────────────────────────────────────────────── */
  function initNav() {
    var toggle = document.querySelector(".nav__toggle");
    var links = document.querySelector(".nav__links");
    if (!toggle || !links) return;
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    links.addEventListener("click", function (e) {
      if (e.target.closest("a")) links.classList.remove("open");
    });
  }

  /* ── Reveal-on-scroll ─────────────────────────────────────────────────── */
  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    if (!items.length || !("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("is-visible"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  }

  /* ── Animated stat counters ───────────────────────────────────────────── */
  function initCounters() {
    var counters = document.querySelectorAll("[data-count]");
    if (!counters.length) return;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    counters.forEach(function (el) {
      var target = parseInt(el.getAttribute("data-count"), 10) || 0;
      if (reduce) { el.textContent = String(target); return; }
      var start = null, dur = 1100;
      function step(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / dur, 1);
        el.textContent = String(Math.floor(p * target));
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
  }

  /* ── Skeleton -> content swap (simulated async paint for table) ───────── */
  function initSkeletons() {
    var holders = document.querySelectorAll("[data-skeleton]");
    holders.forEach(function (holder) {
      var sk = holder.querySelector(".skeleton-block");
      var content = holder.querySelector(".content-block");
      if (!sk || !content) return;
      window.requestAnimationFrame(function () {
        setTimeout(function () {
          sk.hidden = true;
          content.hidden = false;
        }, 280);
      });
    });
  }

  /* ── Auto-dismiss flash messages ──────────────────────────────────────── */
  function initFlashes() {
    document.querySelectorAll(".flash").forEach(function (el) {
      setTimeout(function () {
        el.style.transition = "opacity .4s, transform .4s";
        el.style.opacity = "0";
        el.style.transform = "translateY(-8px)";
        setTimeout(function () { el.remove(); }, 400);
      }, 5000);
    });
  }

  document.addEventListener("click", function (e) {
    if (e.target.closest(".theme-toggle")) toggleTheme();
  });

  initTheme();
  document.addEventListener("DOMContentLoaded", function () {
    initNav();
    initReveal();
    initCounters();
    initSkeletons();
    initFlashes();
  });
})();
