/* Stellar Packaging Solutions - site behaviour (no dependencies) */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- mobile menu */
  var btn = $(".menu-btn"), menu = $("#mobile-menu");
  if (btn && menu) {
    var close = function (focus) {
      menu.hidden = true; btn.setAttribute("aria-expanded", "false");
      if (focus) btn.focus();
    };
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") !== "true";
      btn.setAttribute("aria-expanded", String(open)); menu.hidden = !open;
    });
    $$("a", menu).forEach(function (a) { a.addEventListener("click", function () { close(false); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !menu.hidden) close(true); });
    document.addEventListener("pointerdown", function (e) {
      if (!menu.hidden && !e.target.closest(".site-header")) close(false);
    });
    window.matchMedia("(min-width:1080px)").addEventListener("change", function (m) { if (m.matches) close(false); });
  }

  /* ---------- production stages (accordion on desktop, plain list on small screens) */
  var stageList = $("[data-stages]");
  if (stageList) {
    var stages = $$("[data-stage]", stageList), mq = window.matchMedia("(min-width:960px)");
    var activate = function (i) {
      stages.forEach(function (s, n) {
        var on = n === i;
        s.classList.toggle("is-active", on);
        $(".stage__btn", s).setAttribute("aria-expanded", String(on));
      });
    };
    var apply = function () {
      stages.forEach(function (s) {
        var b = $(".stage__btn", s);
        if (mq.matches) { b.disabled = false; } else { b.disabled = true; b.removeAttribute("aria-expanded"); s.classList.remove("is-active"); }
      });
      if (mq.matches) activate(Math.max(0, stages.findIndex(function (s) { return s.classList.contains("is-active"); })));
    };
    stages.forEach(function (s, i) {
      var b = $(".stage__btn", s);
      b.addEventListener("click", function () { if (mq.matches) activate(i); });
      b.addEventListener("mouseenter", function () { if (mq.matches && window.matchMedia("(hover:hover)").matches) activate(i); });
      b.addEventListener("focus", function () { if (mq.matches) activate(i); });
    });
    mq.addEventListener("change", apply); apply();
  }

  /* ---------- products index: highlight current section */
  var idx = $$(".prod-index a");
  if (idx.length && "IntersectionObserver" in window) {
    var map = {};
    idx.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { idx.forEach(function (a) { a.classList.remove("is-current"); }); var a = map[en.target.id]; if (a) a.classList.add("is-current"); }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  /* ---------- quote form */
  var form = $("#quote-form");
  if (!form) return;
  var M = JSON.parse(form.dataset.messages), maxMb = parseInt(form.dataset.maxMb, 10) || 10;
  var errBox = $(".form-errors", form), fallback = $(".form-fallback", form), submit = $("button[type=submit]", form);
  var okBox = $("#form-success"), ctx = $("#context");
  var touched = false;
  var FIELDS = ["name", "company", "email", "phone", "category", "requirements", "artwork"];

  /* prefill from the URL: ?product=slug  ?industry=slug  ?topic=specs */
  (function () {
    var q = new URLSearchParams(location.search), p = q.get("product"), ind = q.get("industry"), topic = q.get("topic"), text = "";
    if (p) { var sel = $("#category"); if (sel && $("option[value='" + p.replace(/[^a-z0-9-]/gi, "") + "']", sel)) sel.value = p.replace(/[^a-z0-9-]/gi, ""); }
    if (ind && M.industries[ind]) text = M.topic_industry.replace("{name}", M.industries[ind]);
    else if (topic === "specs") text = M.topic_specs;
    if (text) { ctx.textContent = text; ctx.hidden = false; $("#industry").value = text; }
  })();

  function fieldEl(n) { return form.elements[n]; }
  function setError(n, msg) {
    var el = fieldEl(n), wrap = el.closest(".field"), out = $("#" + n + "-error");
    wrap.classList.toggle("has-error", !!msg);
    if (msg) { el.setAttribute("aria-invalid", "true"); out.textContent = msg; out.hidden = false; }
    else { el.removeAttribute("aria-invalid"); out.textContent = ""; out.hidden = true; }
  }
  function check(n) {
    var el = fieldEl(n), v = (el.value || "").trim(), msg = "";
    if (n === "name" || n === "company") { if (v.length < 2) msg = M[n]; }
    else if (n === "email") { if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = M.email; }
    else if (n === "phone") {
      var digits = v.replace(/\D/g, "");
      if (!/^[+\d][\d\s().\-]*$/.test(v) || digits.length < 8 || digits.length > 15) msg = M.phone;
    }
    else if (n === "category") { if (!v) msg = M.category; }
    else if (n === "requirements") { if (v.length < 10) msg = M.requirements; }
    else if (n === "artwork") {
      var f = el.files && el.files[0];
      if (f) {
        if (!/\.(pdf|ai|eps|psd|png|jpe?g|zip)$/i.test(f.name)) msg = M.file_type;
        else if (f.size > maxMb * 1024 * 1024) msg = M.file_size.replace("{mb}", maxMb);
      }
    }
    setError(n, msg); return msg;
  }
  function validateAll() {
    var list = [];
    FIELDS.forEach(function (n) { var m = check(n); if (m) list.push({ n: n, m: m }); });
    return list;
  }
  function showSummary(list) {
    errBox.textContent = "";
    var p = document.createElement("p"); p.textContent = M.summary; errBox.appendChild(p);
    var ul = document.createElement("ul");
    list.forEach(function (it) {
      var li = document.createElement("li"), a = document.createElement("a");
      a.href = "#" + it.n; a.textContent = M.labels[it.n] ? M.labels[it.n] + ": " + it.m : it.m;
      a.addEventListener("click", function (e) { e.preventDefault(); fieldEl(it.n).focus(); });
      li.appendChild(a); ul.appendChild(li);
    });
    errBox.appendChild(ul); errBox.hidden = false; errBox.focus();
  }
  FIELDS.forEach(function (n) {
    var el = fieldEl(n);
    el.addEventListener("blur", function () { if (touched || (el.value || "").trim()) { check(n); } });
    el.addEventListener("input", function () { if (el.closest(".field").classList.contains("has-error")) check(n); });
    el.addEventListener("change", function () { if (n === "artwork" || n === "category") check(n); });
  });

  function summaryText() {
    var parts = [M.wa_intro, ""];
    ["name", "company", "email", "phone", "category", "quantity", "requirements", "message"].forEach(function (n) {
      var el = fieldEl(n); if (!el) return;
      var v = (el.value || "").trim(); if (!v) return;
      if (n === "category") v = el.options[el.selectedIndex].text;
      parts.push((M.labels[n] || n) + ": " + v);
    });
    if ($("#industry").value) parts.push($("#industry").value);
    return parts.join("\n");
  }
  function showFallback(reason) {
    fallback.textContent = "";
    var h = document.createElement("h3"); h.textContent = M.error_title;
    var p = document.createElement("p"); p.textContent = M.error_text + (reason ? " (" + reason + ")" : "");
    var row = document.createElement("div"); row.className = "row";
    var text = summaryText();
    var wa = document.createElement("a"); wa.className = "btn btn--primary"; wa.target = "_blank"; wa.rel = "noopener";
    wa.href = "https://wa.me/" + form.dataset.wa + "?text=" + encodeURIComponent(text); wa.textContent = M.wa_label;
    var mail = document.createElement("a"); mail.className = "link-arrow";
    mail.href = "mailto:" + form.dataset.email + "?subject=" + encodeURIComponent(M.subject) + "&body=" + encodeURIComponent(text);
    mail.textContent = M.mail_label;
    row.appendChild(wa); row.appendChild(mail);
    fallback.appendChild(h); fallback.appendChild(p); fallback.appendChild(row);
    fallback.hidden = false; fallback.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }
  function showSuccess(ref) {
    form.hidden = true; ctx.hidden = true; okBox.textContent = "";
    var h = document.createElement("h2"); h.textContent = M.success_title;
    var p = document.createElement("p"); p.textContent = M.success_text;
    okBox.appendChild(h); okBox.appendChild(p);
    if (ref) { var r = document.createElement("p"); r.className = "fine"; r.textContent = M.reference + ": " + ref; okBox.appendChild(r); }
    okBox.hidden = false; okBox.focus(); okBox.scrollIntoView({ block: "start", behavior: "smooth" });
  }
  function setBusy(b) {
    submit.disabled = b; submit.setAttribute("aria-busy", String(b));
    $(".btn__label", submit).textContent = b ? M.sending : submit.dataset.label;
  }
  submit.dataset.label = $(".btn__label", submit).textContent;

  form.addEventListener("submit", function (e) {
    e.preventDefault(); touched = true; fallback.hidden = true;
    var list = validateAll();
    if (list.length) { showSummary(list); return; }
    errBox.hidden = true;
    if ((form.elements.website.value || "").length) { return; }     /* honeypot */
    var ctrl = new AbortController(), timer = setTimeout(function () { ctrl.abort(); }, 30000);
    setBusy(true);
    fetch(form.dataset.endpoint, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" }, signal: ctrl.signal })
      .then(function (res) {
        return res.json().catch(function () { return null; }).then(function (data) {
          if (res.ok && data && data.ok === true) showSuccess(data.reference);
          else showFallback(data && data.error ? data.error : "HTTP " + res.status);
        });
      })
      .catch(function (err) { showFallback(err && err.name === "AbortError" ? "timeout" : "network"); })
      .then(function () { clearTimeout(timer); setBusy(false); });
  });
})();
