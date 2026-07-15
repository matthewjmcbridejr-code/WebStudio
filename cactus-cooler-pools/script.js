(() => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // —— Scroll progress ——
  const progress = document.getElementById("scroll-progress");
  const onScrollProgress = () => {
    if (!progress) return;
    const h = document.documentElement;
    const max = h.scrollHeight - h.clientHeight;
    const pct = max > 0 ? (h.scrollTop / max) * 100 : 0;
    progress.style.width = `${pct}%`;
  };
  window.addEventListener("scroll", onScrollProgress, { passive: true });
  onScrollProgress();

  // —— Mobile nav ——
  const toggle = document.querySelector(".nav-toggle");
  const mobileNav = document.getElementById("mobile-nav");
  if (toggle && mobileNav) {
    toggle.addEventListener("click", () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      mobileNav.hidden = open;
    });
    mobileNav.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        toggle.setAttribute("aria-expanded", "false");
        mobileNav.hidden = true;
      });
    });
  }

  // —— Bubbles ——
  const bubbleHost = document.getElementById("bubbles");
  if (bubbleHost && !reduceMotion) {
    const count = window.innerWidth < 640 ? 10 : 18;
    for (let i = 0; i < count; i++) {
      const b = document.createElement("span");
      b.className = "bubble";
      const size = 4 + Math.random() * 14;
      b.style.width = `${size}px`;
      b.style.height = `${size}px`;
      b.style.left = `${Math.random() * 100}%`;
      b.style.animationDuration = `${8 + Math.random() * 14}s`;
      b.style.animationDelay = `${Math.random() * 10}s`;
      bubbleHost.appendChild(b);
    }
  }

  // —— Scroll reveals ——
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in"));
  }

  // —— Counters + ring ——
  const ring = document.querySelector(".stat-ring");
  const counters = document.querySelectorAll("[data-count]");
  let counted = false;

  const animateCount = (el, target, suffix, duration = 1400) => {
    const start = performance.now();
    const step = (now) => {
      const t = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      const val = Math.round(target * eased);
      el.textContent = `${val}${suffix || ""}`;
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  const runCounters = () => {
    if (counted) return;
    counted = true;
    ring?.classList.add("is-on");
    counters.forEach((el) => {
      const target = Number(el.getAttribute("data-count")) || 0;
      const suffix = el.getAttribute("data-suffix") || "";
      if (reduceMotion) {
        el.textContent = `${target}${suffix}`;
      } else {
        animateCount(el, target, suffix);
      }
    });
  };

  if (ring && "IntersectionObserver" in window) {
    const cio = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting) {
          runCounters();
          cio.disconnect();
        }
      },
      { threshold: 0.4 }
    );
    cio.observe(ring);
  } else {
    runCounters();
  }

  // —— Before/after slider ——
  const ba = document.getElementById("ba-slider");
  const baAfter = document.getElementById("ba-after");
  const baHandle = document.getElementById("ba-handle");
  const baRange = document.getElementById("ba-range");

  const setBA = (pct) => {
    const p = Math.max(0, Math.min(100, pct));
    if (baAfter) baAfter.style.width = `${p}%`;
    if (baHandle) baHandle.style.left = `${p}%`;
    if (baRange) baRange.value = String(p);
  };

  if (baRange) {
    baRange.addEventListener("input", () => setBA(Number(baRange.value)));
  }

  // —— Card spotlight + light tilt ——
  document.querySelectorAll(".svc-card").forEach((card) => {
    card.addEventListener("pointermove", (e) => {
      const r = card.getBoundingClientRect();
      const x = e.clientX - r.left;
      const y = e.clientY - r.top;
      card.style.setProperty("--mx", `${x}px`);
      card.style.setProperty("--my", `${y}px`);

      if (reduceMotion || window.innerWidth < 900) return;
      const px = (x / r.width - 0.5) * 8;
      const py = (y / r.height - 0.5) * -8;
      card.style.transform = `perspective(800px) rotateY(${px}deg) rotateX(${py}deg) translateY(-4px)`;
    });
    card.addEventListener("pointerleave", () => {
      card.style.transform = "";
    });
  });

  // —— Prefill service from cards ——
  const serviceSelect = document.getElementById("service");
  document.querySelectorAll("[data-service]").forEach((link) => {
    link.addEventListener("click", () => {
      const v = link.getAttribute("data-service");
      if (serviceSelect && v) serviceSelect.value = v;
    });
  });

  // —— Sticky CTA hide on form ——
  const sticky = document.getElementById("sticky-call");
  const form = document.getElementById("quote-form");
  if (sticky && form && "IntersectionObserver" in window) {
    const sio = new IntersectionObserver(
      ([e]) => sticky.classList.toggle("is-hidden", e.isIntersecting),
      { threshold: 0.12 }
    );
    sio.observe(form);
  }

  // —— Demo form ——
  const success = document.getElementById("form-success");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const name = form.querySelector("#name");
      const phone = form.querySelector("#phone");
      let ok = true;
      [name, phone].forEach((f) => {
        if (!f) return;
        const valid = f.value.trim().length > 0;
        f.classList.toggle("is-invalid", !valid);
        if (!valid) ok = false;
      });
      if (!ok) {
        form.querySelector(".is-invalid")?.focus();
        return;
      }
      if (success) {
        success.hidden = false;
        success.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "nearest" });
      }
      form.reset();
      [name, phone].forEach((f) => f?.classList.remove("is-invalid"));
    });
  }
})();
