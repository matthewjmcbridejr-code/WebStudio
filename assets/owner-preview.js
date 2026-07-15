/* Marius Web Studio shared behaviors:
   - owner-preview bar + drawer (config from <script type="application/json" id="mw-config">)
   - presentation mode (hides the demo layer; persists in localStorage)
   - mobile nav toggle for [data-nav-toggle]
   - reveal-on-scroll for .reveal (respects prefers-reduced-motion) */
(function () {
  "use strict";

  var OFFER = {
    name: "Marius Web Studio",
    person: "Matt McBride",
    phone: "910-264-5761",
    tel: "+19102645761",
    email: "matt@usemarius.com",
    site: "https://usemarius.com",
  };

  var cfgEl = document.getElementById("mw-config");
  var cfg = { business: document.title, notes: [], estimate: "" };
  if (cfgEl) {
    try {
      var parsed = JSON.parse(cfgEl.textContent);
      for (var k in parsed) cfg[k] = parsed[k];
    } catch (e) {
      /* keep defaults */
    }
  }

  /* ---- demo bar ---- */
  var bar = document.createElement("div");
  bar.className = "mw-bar";
  bar.setAttribute("role", "note");
  bar.innerHTML =
    "<span>Speculative demo by <strong>Marius Web Studio</strong> — not the business’s official site.</span>" +
    '<button type="button" data-mw="open" aria-expanded="false">For the owner</button>' +
    '<button type="button" data-mw="present">Hide demo bar</button>';
  document.body.insertBefore(bar, document.body.firstChild);

  /* ---- owner drawer ---- */
  var drawer = document.createElement("section");
  drawer.className = "mw-drawer";
  drawer.id = "mw-drawer";
  drawer.setAttribute("aria-label", "Information for the business owner");
  drawer.hidden = true;

  var notesHtml = (cfg.notes || [])
    .map(function (n) {
      return "<li>" + n + "</li>";
    })
    .join("");

  drawer.innerHTML =
    '<div class="mw-drawer-inner mw-drawer-wrap">' +
    '<button type="button" class="mw-close" data-mw="close" aria-label="Close owner panel">✕</button>' +
    "<h2>Built for " + cfg.business + " — free to preview, yours if you want it</h2>" +
    '<p class="mw-note">This is a speculative demo. Facts were pulled from your public listings; anything wrong is fixed before launch. No obligation.</p>' +
    (notesHtml ? "<h3>What was personalized</h3><ul>" + notesHtml + "</ul>" : "") +
    (cfg.estimate
      ? "<h3>Break-even, roughly (estimate only)</h3><p>" + cfg.estimate + "</p>"
      : "") +
    "<h3>The offer</h3>" +
    '<div class="mw-offer"><span>First month free</span><span>$75/month managed</span><span>$399 outreach setup special</span></div>' +
    '<p>Managed means hosting, edits, updates, and support are included — you never touch code.</p>' +
    '<div class="mw-contact">' +
    '<a href="tel:' + OFFER.tel + '" data-cta="owner-contact-marius">Call or text Matt · ' + OFFER.phone + "</a>" +
    '<a class="mw-ghost" href="mailto:' + OFFER.email + '" data-cta="owner-contact-marius">' + OFFER.email + "</a>" +
    '<a class="mw-ghost" href="' + OFFER.site + '" data-cta="owner-contact-marius">usemarius.com</a>' +
    "</div></div>";
  document.body.appendChild(drawer);

  var openBtn = bar.querySelector('[data-mw="open"]');

  function setDrawer(open) {
    drawer.hidden = false;
    /* allow transition after unhide */
    requestAnimationFrame(function () {
      drawer.classList.toggle("is-open", open);
    });
    openBtn.setAttribute("aria-expanded", String(open));
    if (open) drawer.querySelector(".mw-close").focus();
    else openBtn.focus();
  }

  openBtn.addEventListener("click", function () {
    setDrawer(!drawer.classList.contains("is-open"));
  });
  drawer.querySelector('[data-mw="close"]').addEventListener("click", function () {
    setDrawer(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && drawer.classList.contains("is-open")) setDrawer(false);
  });

  /* ---- presentation mode ---- */
  var KEY = "marius-present";
  function applyPresent(on) {
    document.body.classList.toggle("mw-present", on);
  }
  bar.querySelector('[data-mw="present"]').addEventListener("click", function () {
    try {
      localStorage.setItem(KEY, "1");
    } catch (e) {}
    applyPresent(true);
  });
  try {
    if (localStorage.getItem(KEY) === "1") applyPresent(true);
  } catch (e) {}
  /* triple-tap top-left corner (or press "m") restores the demo bar */
  document.addEventListener("keydown", function (e) {
    if (e.key === "m" && document.body.classList.contains("mw-present")) {
      try {
        localStorage.removeItem(KEY);
      } catch (e2) {}
      applyPresent(false);
    }
  });

  /* ---- mobile nav ---- */
  var navToggle = document.querySelector("[data-nav-toggle]");
  if (navToggle) {
    navToggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      navToggle.setAttribute("aria-expanded", String(open));
    });
    document.querySelectorAll("[data-nav] a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* ---- reveal on scroll ---- */
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var items = document.querySelectorAll(".reveal");
  if (reduce || !("IntersectionObserver" in window)) {
    items.forEach(function (el) {
      el.classList.add("is-in");
    });
  } else {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            en.target.classList.add("is-in");
            io.unobserve(en.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px" }
    );
    items.forEach(function (el) {
      io.observe(el);
    });
  }
})();
