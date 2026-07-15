(() => {
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Scroll progress
  const bar = document.getElementById("scroll-progress");
  const onScroll = () => {
    if (!bar) return;
    const h = document.documentElement;
    const max = h.scrollHeight - h.clientHeight;
    bar.style.width = `${max > 0 ? (h.scrollTop / max) * 100 : 0}%`;
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Mobile nav
  const toggle = document.querySelector(".nav-toggle");
  const mobile = document.getElementById("mobile-nav");
  if (toggle && mobile) {
    toggle.addEventListener("click", () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      mobile.hidden = open;
    });
    mobile.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        toggle.setAttribute("aria-expanded", "false");
        mobile.hidden = true;
      });
    });
  }

  // Hero video fallback
  const vid = document.querySelector(".hero-video");
  if (vid) {
    vid.addEventListener("error", () => {
      vid.style.display = "none";
    });
    // Pause hero video if reduced motion
    if (reduce) {
      vid.pause();
      vid.style.display = "none";
    }
  }

  // Reveals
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
      { threshold: 0.12, rootMargin: "0px 0px -30px 0px" }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in"));
  }

  // Counters
  const counters = document.querySelectorAll("[data-count]");
  let counted = false;
  const runCounts = () => {
    if (counted) return;
    counted = true;
    counters.forEach((el) => {
      const target = Number(el.getAttribute("data-count")) || 0;
      const prefix = el.getAttribute("data-prefix") || "";
      const suffix = el.getAttribute("data-suffix") || "";
      if (reduce) {
        el.textContent = `${prefix}${target}${suffix}`;
        return;
      }
      const start = performance.now();
      const dur = 1200;
      const tick = (now) => {
        const t = Math.min(1, (now - start) / dur);
        const eased = 1 - Math.pow(1 - t, 3);
        el.textContent = `${prefix}${Math.round(target * eased)}${suffix}`;
        if (t < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  };

  const card = document.querySelector(".hero-card");
  if (card && "IntersectionObserver" in window) {
    const cio = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting) {
          runCounts();
          cio.disconnect();
        }
      },
      { threshold: 0.3 }
    );
    cio.observe(card);
  } else {
    runCounts();
  }

  // Before/after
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

  // Package prefill
  const pkg = document.getElementById("pkg");
  document.querySelectorAll("[data-pkg]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const v = btn.getAttribute("data-pkg");
      if (pkg && v) pkg.value = v;
    });
  });

  // Sticky hide on form
  const sticky = document.getElementById("sticky-call");
  const form = document.getElementById("quote-form");
  if (sticky && form && "IntersectionObserver" in window) {
    const sio = new IntersectionObserver(
      ([e]) => sticky.classList.toggle("is-hidden", e.isIntersecting),
      { threshold: 0.12 }
    );
    sio.observe(form);
  }

  // Form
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
        success.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "nearest" });
      }
      form.reset();
      [name, phone].forEach((f) => f?.classList.remove("is-invalid"));
    });
  }

  // Gallery lightbox
  const lb = document.getElementById("lightbox");
  const lbImg = document.getElementById("lb-img");
  const lbClose = document.querySelector(".lb-close");
  document.querySelectorAll(".gal img").forEach((img) => {
    img.addEventListener("click", () => {
      if (!lb || !lbImg) return;
      lbImg.src = img.src.replace(/w=\d+/, "w=1600");
      lbImg.alt = img.alt || "";
      lb.hidden = false;
      document.body.style.overflow = "hidden";
    });
  });
  const closeLb = () => {
    if (!lb) return;
    lb.hidden = true;
    document.body.style.overflow = "";
  };
  lbClose?.addEventListener("click", (e) => {
    e.stopPropagation();
    closeLb();
  });
  lb?.addEventListener("click", closeLb);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeLb();
  });

  // Watch reel scroll
  document.getElementById("watch-reel")?.addEventListener("click", (e) => {
    const reel = document.getElementById("reel");
    if (!reel) return;
    e.preventDefault();
    reel.scrollIntoView({ behavior: reduce ? "auto" : "smooth" });
    const v = reel.querySelector("video");
    if (v && !reduce) {
      setTimeout(() => {
        v.play().catch(() => {});
      }, 400);
    }
  });
})();
