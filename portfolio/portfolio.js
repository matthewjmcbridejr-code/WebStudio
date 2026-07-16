/* Portfolio filters + search */
(function () {
  "use strict";
  var cards = Array.prototype.slice.call(document.querySelectorAll(".card"));
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip"));
  var q = document.getElementById("q");
  var empty = document.getElementById("no-results");
  var resultCount = document.getElementById("result-count");
  var activeFilter = "all";

  cards.forEach(function (card) {
    var link = card.querySelector("a[href^='/']");
    var body = card.querySelector(".card-body");
    if (!link || !body || body.querySelector(".route")) return;
    var route = document.createElement("span");
    route.className = "route";
    route.textContent = link.getAttribute("href");
    body.appendChild(route);
  });

  function apply() {
    var term = (q.value || "").trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var okCat = activeFilter === "all" || card.dataset.cat === activeFilter;
      var okTerm = !term || card.dataset.name.indexOf(term) !== -1;
      var show = okCat && okTerm;
      card.classList.toggle("is-hidden", !show);
      if (show) shown++;
    });
    empty.hidden = shown > 0;
    if (resultCount) {
      resultCount.innerHTML = "<strong>" + shown + "</strong> " + (shown === 1 ? "page" : "pages") + " shown";
    }
  }

  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      activeFilter = chip.dataset.filter;
      chips.forEach(function (c) {
        var on = c === chip;
        c.classList.toggle("is-on", on);
        c.setAttribute("aria-pressed", String(on));
      });
      apply();
    });
  });

  if (q) q.addEventListener("input", apply);
})();
