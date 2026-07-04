/* ============================================================
   ESMM — main.js
   Navigation, FR/AR toggle (RTL), counters, accordions, tabs,
   quiz, cookie banner, newsletter, multi-step pre-registration form
   ============================================================ */
(function () {
  "use strict";

  /* ---------- Language toggle (FR default / AR = RTL) ---------- */
  var LANG_KEY = "esmm-lang";

  function applyLang(lang) {
    var html = document.documentElement;
    html.lang = lang;
    html.dir = lang === "ar" ? "rtl" : "ltr";
    document.querySelectorAll(".lang-switch button").forEach(function (b) {
      b.classList.toggle("active", b.dataset.lang === lang);
    });
    try { localStorage.setItem(LANG_KEY, lang); } catch (e) { /* private mode */ }
  }

  var saved = null;
  try { saved = localStorage.getItem(LANG_KEY); } catch (e) { /* private mode */ }
  applyLang(saved === "ar" ? "ar" : "fr");

  document.addEventListener("click", function (e) {
    var b = e.target.closest(".lang-switch button");
    if (b) applyLang(b.dataset.lang);
  });

  /* ---------- Header / mobile nav ---------- */
  var header = document.querySelector(".site-header");
  window.addEventListener("scroll", function () {
    if (header) header.classList.toggle("scrolled", window.scrollY > 10);
  }, { passive: true });

  var burger = document.querySelector(".burger");
  if (burger) {
    var backdrop = document.createElement("div");
    backdrop.className = "nav-backdrop";
    document.body.appendChild(backdrop);

    function closeNav() {
      document.body.classList.remove("nav-open");
      burger.setAttribute("aria-expanded", "false");
    }
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    backdrop.addEventListener("click", closeNav);
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeNav();
    });
    document.querySelectorAll(".mobile-nav a").forEach(function (a) {
      a.addEventListener("click", closeNav);
    });
  }

  /* ---------- Reveal on scroll ---------- */
  if ("IntersectionObserver" in window) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); ro.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    document.querySelectorAll(".reveal").forEach(function (el) { ro.observe(el); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Animated counters ---------- */
  function animateCounter(el) {
    var target = parseInt(el.dataset.count, 10) || 0;
    var dur = 1400, start = null;
    function tick(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  if ("IntersectionObserver" in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { animateCounter(en.target); co.unobserve(en.target); }
      });
    }, { threshold: 0.5 });
    document.querySelectorAll("[data-count]").forEach(function (el) { co.observe(el); });
  } else {
    document.querySelectorAll("[data-count]").forEach(function (el) { el.textContent = el.dataset.count; });
  }

  /* ---------- Accordions (semesters + FAQ) ---------- */
  function bindAccordion(headSel, itemSel, bodySel) {
    document.querySelectorAll(headSel).forEach(function (head) {
      head.addEventListener("click", function () {
        var item = head.closest(itemSel);
        var body = item.querySelector(bodySel);
        var open = item.classList.toggle("open");
        head.setAttribute("aria-expanded", open ? "true" : "false");
        body.style.maxHeight = open ? body.scrollHeight + "px" : "0px";
      });
    });
  }
  bindAccordion(".acc-head", ".acc-item", ".acc-body");
  bindAccordion(".faq-q", ".faq-item", ".faq-a");

  /* ---------- Level tabs (Technicien / Technicien Spécialisé) ---------- */
  document.querySelectorAll(".level-tabs").forEach(function (tabs) {
    tabs.querySelectorAll(".level-tab").forEach(function (tab) {
      tab.addEventListener("click", function () {
        tabs.querySelectorAll(".level-tab").forEach(function (t) {
          t.classList.remove("active");
          t.setAttribute("aria-selected", "false");
        });
        tab.classList.add("active");
        tab.setAttribute("aria-selected", "true");
        document.querySelectorAll(".tab-panel").forEach(function (p) {
          p.classList.toggle("active", p.id === tab.dataset.target);
        });
      });
    });
  });

  /* ---------- Cookie banner (loi 09-08) ---------- */
  var cookieBanner = document.getElementById("cookie-banner");
  if (cookieBanner) {
    var consent = null;
    try { consent = localStorage.getItem("esmm-cookies"); } catch (e) { /* */ }
    if (!consent) setTimeout(function () { cookieBanner.classList.add("show"); }, 1200);
    cookieBanner.querySelectorAll("[data-consent]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        try { localStorage.setItem("esmm-cookies", btn.dataset.consent); } catch (e) { /* */ }
        cookieBanner.classList.remove("show");
      });
    });
  }

  /* ---------- Newsletter (footer) ---------- */
  document.querySelectorAll(".newsletter-form").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var email = form.querySelector("input[type=email]");
      if (!email.value || !/^\S+@\S+\.\S+$/.test(email.value)) { email.focus(); return; }
      form.nextElementSibling.classList.add("show");
      email.value = "";
    });
  });

  /* ---------- Quiz « Quelle filière me correspond ? » ---------- */
  var QUIZ = [
    {
      q: { fr: "Qu'est-ce qui vous motive le plus ?", ar: "ما الذي يحفزك أكثر؟" },
      opts: [
        { fr: "Aider et soigner les autres", ar: "مساعدة الآخرين والعناية بهم", w: "sante" },
        { fr: "Analyser, expérimenter, comprendre", ar: "التحليل والتجريب والفهم", w: "labo" },
        { fr: "Accueillir, communiquer, voyager", ar: "الاستقبال والتواصل والسفر", w: "tourisme" },
        { fr: "Créer avec la technologie", ar: "الابتكار بواسطة التكنولوجيا", w: "digital" }
      ]
    },
    {
      q: { fr: "Votre environnement de travail idéal ?", ar: "ما هي بيئة العمل المثالية بالنسبة لك؟" },
      opts: [
        { fr: "Hôpital ou clinique", ar: "مستشفى أو مصحة", w: "sante" },
        { fr: "Laboratoire scientifique", ar: "مختبر علمي", w: "labo" },
        { fr: "Hôtel, aéroport, événementiel", ar: "فندق، مطار، فعاليات", w: "tourisme" },
        { fr: "Bureau tech ou télétravail", ar: "مكتب تقني أو عمل عن بعد", w: "digital" }
      ]
    },
    {
      q: { fr: "Quelle matière préférez-vous ?", ar: "ما هي المادة المفضلة لديك؟" },
      opts: [
        { fr: "Sciences de la vie (SVT)", ar: "علوم الحياة والأرض", w: "sante" },
        { fr: "Chimie et biologie", ar: "الكيمياء والبيولوجيا", w: "labo" },
        { fr: "Langues et communication", ar: "اللغات والتواصل", w: "tourisme" },
        { fr: "Mathématiques et informatique", ar: "الرياضيات والمعلوميات", w: "digital" }
      ]
    },
    {
      q: { fr: "Votre projet international ?", ar: "ما هو مشروعك الدولي؟" },
      opts: [
        { fr: "Travailler en Allemagne (santé)", ar: "العمل في ألمانيا (الصحة)", w: "sante" },
        { fr: "Poursuivre des études au Canada", ar: "متابعة الدراسة في كندا", w: "labo" },
        { fr: "Une carrière dans le tourisme mondial", ar: "مهنة في السياحة العالمية", w: "tourisme" },
        { fr: "Travailler à distance pour l'international", ar: "العمل عن بعد لحساب شركات دولية", w: "digital" }
      ]
    }
  ];
  var QUIZ_RESULTS = {
    sante: { fr: "Soins Infirmiers", ar: "العلوم التمريضية", url: "sante.html", cls: "bg-sante",
      dfr: "Le soin, l'humain et une mobilité vers l'Allemagne grâce à l'allemand telc B2 Pflege intégré au cursus.",
      dar: "العناية بالإنسان وإمكانية التنقل نحو ألمانيا بفضل شهادة telc B2 Pflege المدمجة في التكوين." },
    labo: { fr: "Analyses Biomédicales", ar: "التحاليل الطبية", url: "laboratoire.html", cls: "bg-labo",
      dfr: "La rigueur scientifique au service de la santé : laboratoire, industrie pharmaceutique, contrôle qualité.",
      dar: "الدقة العلمية في خدمة الصحة: المختبر، الصناعة الدوائية، مراقبة الجودة." },
    tourisme: { fr: "Accueil, Tourisme & Réception", ar: "الاستقبال والسياحة", url: "tourisme.html", cls: "bg-tourisme",
      dfr: "L'excellence de l'accueil à Marrakech, capitale mondiale du tourisme, avec 3 langues au programme.",
      dar: "التميز في الاستقبال بمراكش، عاصمة السياحة العالمية، مع ثلاث لغات في البرنامج." },
    digital: { fr: "Digital & Intelligence Artificielle", ar: "الرقمنة والذكاء الاصطناعي", url: "digital.html", cls: "bg-digital",
      dfr: "Le métier le plus transversal : développement, data et IA, dans tous les secteurs, partout dans le monde.",
      dar: "المهنة الأكثر شمولية: التطوير والبيانات والذكاء الاصطناعي، في جميع القطاعات وفي كل مكان." }
  };

  var quizModal = document.getElementById("quiz-modal");
  if (quizModal) {
    var qIndex = 0, qScores = {};
    var basePath = quizModal.dataset.base || "";

    function isAr() { return document.documentElement.dir === "rtl"; }

    function renderQuestion() {
      var box = quizModal.querySelector(".quiz-box");
      var item = QUIZ[qIndex];
      var lang = isAr() ? "ar" : "fr";
      var html = '<p class="q-count">' +
        (isAr() ? "السؤال " + (qIndex + 1) + " من " + QUIZ.length : "Question " + (qIndex + 1) + " / " + QUIZ.length) +
        '</p><h3>' + item.q[lang] + '</h3><div class="quiz-opts">';
      item.opts.forEach(function (o, i) {
        html += '<button type="button" class="quiz-opt" data-i="' + i + '">' + o[lang] + "</button>";
      });
      box.innerHTML = html + "</div>";
      box.querySelectorAll(".quiz-opt").forEach(function (btn) {
        btn.addEventListener("click", function () {
          var w = item.opts[+btn.dataset.i].w;
          qScores[w] = (qScores[w] || 0) + 1;
          qIndex++;
          if (qIndex < QUIZ.length) renderQuestion(); else renderResult();
        });
      });
    }

    function renderResult() {
      var best = "sante", max = -1;
      Object.keys(qScores).forEach(function (k) { if (qScores[k] > max) { max = qScores[k]; best = k; } });
      var r = QUIZ_RESULTS[best];
      var lang = isAr() ? "ar" : "fr";
      var iconTpl = document.getElementById("icon-" + best);
      quizModal.querySelector(".quiz-box").innerHTML =
        '<div class="quiz-result">' +
        '<p class="q-count">' + (isAr() ? "النتيجة" : "Votre résultat") + "</p>" +
        '<div class="icon-wrap ' + r.cls + '">' + (iconTpl ? iconTpl.innerHTML : "") + "</div>" +
        "<h3>" + r[lang] + "</h3>" +
        "<p>" + (isAr() ? r.dar : r.dfr) + "</p>" +
        '<a class="btn btn-primary" href="' + basePath + "filieres/" + r.url + '">' +
        (isAr() ? "اكتشف هذه الشعبة" : "Découvrir cette filière") + "</a>" +
        "</div>";
    }

    document.querySelectorAll("[data-open-quiz]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        qIndex = 0; qScores = {};
        quizModal.classList.add("open");
        renderQuestion();
      });
    });
    quizModal.addEventListener("click", function (e) {
      if (e.target === quizModal || e.target.closest(".close-x")) quizModal.classList.remove("open");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") quizModal.classList.remove("open");
    });
  }

  /* ============================================================
     MULTI-STEP PRE-REGISTRATION FORM (admissions.html)
     ============================================================ */
  var form = document.getElementById("preinscription-form");
  if (!form) return;

  // Optional: set to a real endpoint (Formspree, Brevo, custom API…) to
  // actually deliver submissions. Left empty, the form runs client-side only.
  var FORM_ENDPOINT = "";

  var steps = Array.prototype.slice.call(form.querySelectorAll(".fstep"));
  var segs = document.querySelectorAll(".progress-track .seg");
  var labels = document.querySelectorAll(".progress-steps span");
  var current = 0;

  function showStep(i) {
    current = i;
    steps.forEach(function (s, k) { s.classList.toggle("active", k === i); });
    segs.forEach(function (s, k) { s.classList.toggle("done", k <= i); });
    labels.forEach(function (l, k) { l.classList.toggle("active", k === i); });
    var shell = document.querySelector(".form-shell");
    if (shell) shell.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function setError(field, on) {
    var wrap = field.closest(".field");
    if (wrap) wrap.classList.toggle("error", on);
  }

  function validateStep(i) {
    var ok = true;
    var panel = steps[i];
    panel.querySelectorAll("[required]").forEach(function (f) {
      var valid;
      if (f.type === "checkbox") valid = f.checked;
      else if (f.type === "radio") {
        valid = !!panel.querySelector('input[name="' + f.name + '"]:checked');
      } else if (f.type === "file") valid = f.files.length > 0;
      else if (f.type === "email") valid = /^\S+@\S+\.\S+$/.test(f.value.trim());
      else if (f.type === "tel") valid = /^[+\d][\d\s().-]{8,}$/.test(f.value.trim());
      else valid = f.value.trim().length > 0;
      setError(f, !valid);
      if (!valid) ok = false;
    });
    if (!ok) {
      var firstErr = panel.querySelector(".field.error input, .field.error select, .field.error textarea");
      if (firstErr) firstErr.focus();
    }
    return ok;
  }

  form.querySelectorAll("[data-next]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      if (validateStep(current)) showStep(current + 1);
    });
  });
  form.querySelectorAll("[data-prev]").forEach(function (btn) {
    btn.addEventListener("click", function () { showStep(current - 1); });
  });

  // clear error state on interaction
  form.addEventListener("input", function (e) {
    var f = e.target;
    if (f.matches("input, select, textarea")) setError(f, false);
  });

  /* Upload zones */
  var MAX_MB = 5;
  form.querySelectorAll(".upload-zone").forEach(function (zone) {
    var input = zone.querySelector("input[type=file]");
    var fileLabel = zone.querySelector(".uz-file");
    function handleFiles() {
      if (!input.files.length) return;
      var f = input.files[0];
      if (f.size > MAX_MB * 1024 * 1024) {
        input.value = "";
        zone.classList.remove("has-file");
        fileLabel.textContent = "";
        setError(input, true);
        return;
      }
      setError(input, false);
      zone.classList.add("has-file");
      fileLabel.textContent = f.name + " (" + (f.size / 1024 / 1024).toFixed(1) + " Mo)";
    }
    input.addEventListener("change", handleFiles);
    ["dragover", "dragleave", "drop"].forEach(function (ev) {
      zone.addEventListener(ev, function (e) {
        e.preventDefault();
        zone.classList.toggle("drag", ev === "dragover");
        if (ev === "drop" && e.dataTransfer.files.length) {
          input.files = e.dataTransfer.files;
          handleFiles();
        }
      });
    });
  });

  /* Submit */
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!validateStep(current)) return;

    var ref = "ESMM-" + new Date().getFullYear() + "-" +
      Math.random().toString(36).slice(2, 6).toUpperCase() +
      String(Date.now()).slice(-3);

    var submitBtn = form.querySelector("[type=submit]");
    submitBtn.disabled = true;

    function finish() {
      form.querySelector(".form-steps-wrap").style.display = "none";
      var success = document.querySelector(".form-success");
      success.classList.add("active");
      success.querySelector(".ref").textContent = ref;
      var email = form.querySelector("#f-email").value.trim();
      var emailSlot = success.querySelector("[data-email-slot]");
      if (emailSlot) emailSlot.textContent = email;
      segs.forEach(function (s) { s.classList.add("done"); });
      document.querySelector(".form-shell").scrollIntoView({ behavior: "smooth" });
    }

    if (FORM_ENDPOINT) {
      var fd = new FormData(form);
      fd.append("reference", ref);
      fetch(FORM_ENDPOINT, { method: "POST", body: fd })
        .then(finish)
        .catch(function () { submitBtn.disabled = false; alert("Erreur d'envoi — veuillez réessayer. / خطأ في الإرسال — المرجو إعادة المحاولة."); });
    } else {
      setTimeout(finish, 600);
    }
  });
})();
