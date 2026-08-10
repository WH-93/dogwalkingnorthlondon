/* North London Dog Walking - shared site JS */
(function () {
  "use strict";

  /* Mobile nav toggle */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      nav.classList.toggle("open");
    });
  }

  /* Services dropdown toggle for touch */
  var ddBtn = document.querySelector(".has-dropdown > a");
  var dd = document.querySelector(".has-dropdown");
  if (ddBtn && dd && window.innerWidth < 721) {
    ddBtn.addEventListener("click", function (e) {
      e.preventDefault();
      dd.classList.toggle("open");
    });
  }

  /* Gallery scroll buttons */
  var track = document.querySelector(".gallery-track");
  var prev = document.querySelector(".gallery-prev");
  var next = document.querySelector(".gallery-next");
  if (track && prev && next) {
    var step = function () { return Math.min(320, track.clientWidth - 60); };
    prev.addEventListener("click", function () { track.scrollBy({ left: -step(), behavior: "smooth" }); });
    next.addEventListener("click", function () { track.scrollBy({ left: step(), behavior: "smooth" }); });
  }

  /* FAQ: keep one item open at a time */
  var faqItems = document.querySelectorAll(".faq-item");
  if (faqItems.length) {
    faqItems.forEach(function (item) {
      item.addEventListener("toggle", function () {
        if (item.open) {
          faqItems.forEach(function (other) {
            if (other !== item) other.open = false;
          });
        }
      });
    });
  }

  /* Contact form: POST via FormSubmit.co
     IMPORTANT: replace hello@dogwalkingnorthlondon.co.uk with the real inbox
     before go-live, and confirm the FormSubmit alias is activated. */
  var form = document.getElementById("contactForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      var consent = form.querySelector('input[name="consent"]');
      if (consent && !consent.checked) {
        e.preventDefault();
        alert("Please tick the consent box so we can reply to your enquiry.");
        return;
      }
      var btn = form.querySelector('button[type="submit"]');
      if (btn) {
        btn.disabled = true;
        btn.textContent = "Sending...";
      }
    });
  }
})();
