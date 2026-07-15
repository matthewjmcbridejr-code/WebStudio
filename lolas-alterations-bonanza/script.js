(() => {
  const btn = document.querySelector(".menu-btn");
  const mobile = document.getElementById("mobile-nav");
  if (btn && mobile) {
    btn.addEventListener("click", () => {
      const open = mobile.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
    mobile.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => {
        mobile.classList.remove("open");
        btn.setAttribute("aria-expanded", "false");
      })
    );
  }
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add("in"));
  const form = document.getElementById("demo-form");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const tel = form.getAttribute("data-tel");
      const hint = document.getElementById("form-hint");
      if (hint) hint.textContent = "Sample form — opening a call to the real business.";
      if (tel) location.href = `tel:${tel}`;
    });
  }
})();
