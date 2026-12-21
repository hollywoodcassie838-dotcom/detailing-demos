(function () {
  "use strict";

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");

  function setMenu(open) {
    if (!toggle || !nav) return;
    nav.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.textContent = open ? "Close" : "Menu";
  }

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      setMenu(!nav.classList.contains("is-open"));
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenu(false);
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") setMenu(false);
    });

    document.addEventListener("click", function (event) {
      if (!nav.classList.contains("is-open")) return;
      if (nav.contains(event.target) || toggle.contains(event.target)) return;
      setMenu(false);
    });
  }

  var form = document.getElementById("quote-form");
  if (!form) return;

  var confirmation = document.getElementById("quote-confirmation");
  var details = document.getElementById("quote-details");
  var thanksName = document.getElementById("thanks-name");
  var editButton = document.getElementById("quote-edit");
  var status = document.getElementById("form-status");

  var fields = [
    { name: "name", label: "Name", validate: function (value) { return value.trim().length >= 2 || "Enter your name."; } },
    { name: "phone", label: "Phone", validate: function (value) { return value.replace(/\D/g, "").length >= 10 || "Enter a 10-digit phone number."; } },
    { name: "email", label: "Email", validate: function (value) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim()) || "Enter a valid email address."; } },
    { name: "vehicle", label: "Vehicle", validate: function (value) { return value.trim().length >= 2 || "Tell us the year, make, and model."; } },
    { name: "service", label: "Service", validate: function (value) { return value.trim().length > 0 || "Choose a service."; } },
    { name: "timing", label: "Preferred timing" },
    { name: "place", label: "Where to meet the vehicle" },
    { name: "notes", label: "Notes" }
  ];

  function wrapFor(name) {
    return form.querySelector('[data-field="' + name + '"]');
  }

  function showError(name, message) {
    var wrap = wrapFor(name);
    var input = form.elements[name];
    var error = wrap.querySelector(".field-error");
    if (message) {
      wrap.classList.add("is-invalid");
      input.setAttribute("aria-invalid", "true");
      error.textContent = message;
    } else {
      wrap.classList.remove("is-invalid");
      input.removeAttribute("aria-invalid");
      error.textContent = "";
    }
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var firstInvalid = null;
    var values = {};

    fields.forEach(function (field) {
      var input = form.elements[field.name];
      var raw = input.value;
      values[field.name] = raw.trim();
      var message = "";
      if (field.validate) {
        var result = field.validate(raw);
        if (result !== true) message = result;
      }
      showError(field.name, message);
      if (message && !firstInvalid) firstInvalid = input;
    });

    function reveal(el, block) {
      var header = document.querySelector(".site-header");
      var offset = header ? header.getBoundingClientRect().height + 16 : 88;
      var rect = el.getBoundingClientRect();
      var top = rect.top + window.scrollY - offset;
      if (block === "center") top -= (window.innerHeight - offset) / 2 - rect.height / 2;
      window.scrollTo({ top: Math.max(0, top), left: 0, behavior: "instant" });
      el.focus({ preventScroll: true });
    }

    if (firstInvalid) {
      if (status) status.textContent = "Please fix the highlighted fields.";
      reveal(firstInvalid, "center");
      return;
    }

    thanksName.textContent = values.name;
    details.replaceChildren();

    fields.forEach(function (field) {
      if (!values[field.name]) return;
      var row = document.createElement("div");
      var term = document.createElement("dt");
      var value = document.createElement("dd");
      term.textContent = field.label;
      value.textContent = values[field.name];
      row.append(term, value);
      details.append(row);
    });

    form.hidden = true;
    confirmation.hidden = false;
    if (status) status.textContent = "Quote summary ready for " + values.name + ".";
    reveal(confirmation, "start");
  });

  if (editButton) {
    editButton.addEventListener("click", function () {
      confirmation.hidden = true;
      form.hidden = false;
      if (status) status.textContent = "";
      form.elements.name.focus();
    });
  }
})();
