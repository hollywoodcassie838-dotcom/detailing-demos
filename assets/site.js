(function () {
  const toggle = document.querySelector(".nav-toggle");
  const drawer = document.querySelector(".drawer");
  function setNav(open) {
    document.body.classList.toggle("nav-open", open);
    if (toggle) toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }
  if (toggle) {
    toggle.addEventListener("click", function () {
      setNav(!document.body.classList.contains("nav-open"));
    });
  }
  if (drawer) {
    drawer.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { setNav(false); });
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") setNav(false);
  });

  document.querySelectorAll(".gloss").forEach(function (g) {
    const range = g.querySelector('input[type="range"]');
    if (!range) return;
    const paint = function () { g.style.setProperty("--pos", range.value + "%"); };
    range.addEventListener("input", paint);
    paint();
  });

  document.querySelectorAll("[data-picker]").forEach(function (root) {
    const field = document.querySelector("#serviceField");
    const total = root.querySelector("[data-total]");
    function sync() {
      const picks = Array.prototype.slice.call(root.querySelectorAll(".pick[aria-pressed='true']"));
      if (field) field.value = picks.map(function (p) { return p.getAttribute("data-service"); }).join("; ");
      if (total) {
        const sum = picks.reduce(function (n, p) { return n + Number(p.getAttribute("data-price") || 0); }, 0);
        total.textContent = sum ? "From $" + sum : "Request a free quote";
      }
    }
    root.querySelectorAll(".pick").forEach(function (btn) {
      btn.addEventListener("click", function () {
        const single = btn.hasAttribute("data-single");
        if (single) {
          root.querySelectorAll(".pick[data-single]").forEach(function (other) {
            if (other !== btn) other.setAttribute("aria-pressed", "false");
          });
          btn.setAttribute("aria-pressed", "true");
        } else {
          btn.setAttribute("aria-pressed", btn.getAttribute("aria-pressed") === "true" ? "false" : "true");
        }
        sync();
      });
    });
    sync();
  });

  const form = document.querySelector(".quote-form");
  const confirm = document.querySelector(".confirm");
  if (form && confirm) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      confirm.querySelectorAll("[data-fill]").forEach(function (node) {
        const key = node.getAttribute("data-fill");
        node.textContent = (data.get(key) || "").toString().trim();
      });
      form.hidden = true;
      confirm.hidden = false;
      confirm.focus();
    });
    const edit = confirm.querySelector("[data-edit]");
    if (edit) {
      edit.addEventListener("click", function () {
        confirm.hidden = true;
        form.hidden = false;
        form.querySelector("input, textarea, select").focus();
      });
    }
  }
})();
