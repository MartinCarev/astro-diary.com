/* AstroDiary web chart funnel. Same steps and motion as the app onboarding, then the Plus paywall.
 * Answers live in sessionStorage only. The only network call is the place search (Open-Meteo geocoding). */
(function () {
  var C = JSON.parse(document.getElementById("funnel-copy").textContent);
  var CFG = JSON.parse(document.getElementById("funnel-config").textContent);
  var LANG = document.documentElement.lang;
  var GLYPHS = "♈♉♊♋♌♍♎♏♐♑♒♓", ELEM = ["F", "E", "A", "W"];
  var KEY = "ad-funnel";

  // ---------- state ----------
  var S = {};
  try { S = JSON.parse(sessionStorage.getItem(KEY) || "{}"); } catch (e) {}
  try {
    var m = JSON.parse(sessionStorage.getItem("ad-match") || "null");
    if (m && !S.fromMatch) { S.n1 = m.n1 || S.n1; S.d1 = m.d1 || S.d1; S.n2 = m.n2 || S.n2; S.d2 = m.d2 || S.d2; S.fromMatch = true; }
  } catch (e) {}
  S.goals = S.goals || []; S.plan = S.plan || "yearly";
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

  // ---------- helpers ----------
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function f(s, v) { return s.replace(/\{(\w+)\}/g, function (_, k) { return v && v[k] != null ? v[k] : "{" + k + "}"; }); }
  function them() { return S.n2 || C.them; }
  function g(i) { return '<span class="g">' + GLYPHS[i] + "︎</span>"; }
  function money(n) { return new Intl.NumberFormat(CFG.locale, { style: "currency", currency: CFG.currency, maximumFractionDigits: n % 1 ? 2 : 0 }).format(n); }
  function pct(n) { return new Intl.NumberFormat(CFG.locale, { style: "percent" }).format(n / 100); }
  function fmtDate(d) { var p = d.split("-").map(Number); return new Intl.DateTimeFormat(LANG, { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(Date.UTC(p[0], p[1] - 1, p[2])); }
  function plural(forms, n) { var k = new Intl.PluralRules(LANG).select(n); return f(forms[k] || forms.other, { days: n }); }
  var RC = {};
  function loadRC() {
    if (RC.offering) return Promise.resolve(RC.offering);
    var stub = window.__AD_RC_STUB; // test hook only
    return (stub ? Promise.resolve(stub) : import("https://cdn.jsdelivr.net/npm/@revenuecat/purchases-js@" + CFG.rc.sdk + "/+esm")).then(function (m) {
      RC.mod = m;
      var id = null; try { id = localStorage.getItem("ad-rc-id"); } catch (e) {}
      if (!id) { id = m.Purchases.generateRevenueCatAnonymousAppUserId(); try { localStorage.setItem("ad-rc-id", id); } catch (e) {} }
      RC.purchases = m.Purchases.configure({ apiKey: CFG.rc.apiKey, appUserId: id });
      return RC.purchases.getOfferings();
    }).then(function (o) {
      RC.offering = (CFG.rc.offering && o.all && o.all[CFG.rc.offering]) || o.current;
      if (!RC.offering) throw new Error("no offering");
      return RC.offering;
    });
  }
  function deg(lon) { var d = lon % 30, i = Math.floor(d); return i + "°" + String(Math.floor((d - i) * 60)).padStart(2, "0") + "′"; }
  var I = {
    back: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    check: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    lock: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/></svg>',
    star: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l1.9 7.6 7.6 1.9-7.6 1.9L12 21.5l-1.9-7.6L2.5 12l7.6-1.9z"/></svg>',
    compass: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>',
    pair: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="9" cy="12" r="6"/><circle cx="15" cy="12" r="6"/></svg>',
    shield: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5.5c0 4.2-3 7.7-7 9.5-4-1.8-7-5.3-7-9.5V6z"/><path d="M9 12l2 2 4-4"/></svg>'
  };

  // ---------- steps ----------
  // q: counts toward the progress line (like the app's 12 question steps)
  var ORDER = ["intro", "rel", "goals", "name", "date", "time", "place", "them_name", "them_date", "them_time", "them_place", "method", "reading", "reveal", "paywall", "app", "done"];
  var SKIP = {
    name: function () { return !!S.n1 && S.fromMatch; },
    date: function () { return !!S.d1 && S.fromMatch; },
    them_name: function () { return !!S.n2 && S.fromMatch; },
    them_date: function () { return !!S.d2 && S.fromMatch; },
    app: function () { return true; },
    done: function () { return true; }
  };
  var Q = ["rel", "goals", "name", "date", "time", "place", "them_name", "them_date", "them_time", "them_place"];
  function path() { return ORDER.filter(function (id) { return !(SKIP[id] && SKIP[id]()); }); }

  var app = document.querySelector(".f-app"), stage = app.querySelector(".f-stage"),
      backBtn = app.querySelector(".f-back"), prog = app.querySelector(".f-progress"), bar = prog.querySelector("b");
  var current = null, timers = [];

  function clearTimers() { timers.forEach(clearTimeout); timers = []; }
  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }

  function go(id, opts) {
    opts = opts || {};
    clearTimers();
    var old = stage.querySelector(".f-step");
    var render = function () {
      current = id; S.step = id; save();
      var def = STEPS[id]();
      var el = document.createElement("section");
      el.className = "f-step" + (opts.back ? " back" : "");
      el.innerHTML = def.html;
      el.querySelectorAll(".st").forEach(function (n, i) { n.style.setProperty("--i", i); });
      stage.innerHTML = ""; stage.appendChild(el);
      var qs = path().filter(function (s) { return Q.indexOf(s) >= 0; });
      var qi = qs.indexOf(id);
      prog.classList.toggle("off", qi < 0);
      bar.style.width = qi < 0 ? (id === "method" ? "100%" : "0") : ((qi + 1) / qs.length * 100) + "%";
      backBtn.hidden = def.noBack || path().indexOf(id) === 0;
      document.body.classList.toggle("pw", id === "paywall" || id === "app");
      if (def.bind) def.bind(el);
      window.scrollTo(0, 0);
      if (!opts.pop) history.pushState({ step: id }, "", "#" + id);
    };
    if (old) { old.classList.add("out"); if (opts.back) old.classList.add("back"); setTimeout(render, 250); } else render();
  }
  function next() { var p = path(); go(p[p.indexOf(current) + 1]); }
  function prev() { history.back(); }
  backBtn.addEventListener("click", prev);
  window.addEventListener("popstate", function (e) {
    var id = e.state && e.state.step;
    if (id && STEPS[id] && id !== "reading") go(id, { back: true, pop: true });
    else if (id === "reading") history.back();
  });

  function foot(btn, extra) { return '<div class="f-foot st">' + btn + (extra || "") + "</div>"; }
  function btn(label, attrs) { return '<button class="f-btn" data-next ' + (attrs || "") + ">" + esc(label) + "</button>"; }
  function head(title, why) { return '<h1 class="f-title st">' + esc(title) + "</h1>" + (why ? '<p class="f-why st">' + esc(why) + "</p>" : ""); }
  function onNext(el, fn) { el.querySelector("[data-next]").addEventListener("click", fn || next); }

  var STEPS = {
    intro: function () {
      var a = S.d1 ? g(Astro.sign(Astro.chart({ date: S.d1 }).sun)) : "", b = S.d2 ? g(Astro.sign(Astro.chart({ date: S.d2 }).sun)) : "";
      return {
        html: '<div class="f-body f-center">' +
          '<div class="f-pair st f-glow"><span class="f-disc">' + a + '</span><span class="f-disc l">' + b + "</span></div>" +
          '<div class="f-label st">' + esc(C.intro_label) + '</div><h1 class="f-title st" style="margin-top:12px">' + esc(f(C.intro_title, { name: them() })) + "</h1>" +
          '<p class="f-why st" style="font-size:17px;line-height:25px">' + esc(C.intro_sub) + "</p></div>" +
          foot(btn(C.begin), '<p class="f-legal">' + f(esc(C.legal), { terms: '<a href="' + CFG.terms + '">' + esc(C.terms_w) + "</a>", privacy: '<a href="' + CFG.privacy + '">' + esc(C.privacy_w) + "</a>" }) + "</p>"),
        bind: function (el) { onNext(el); }
      };
    },
    rel: function () {
      return {
        html: '<div class="f-body">' + head(f(C.rel_title, { name: them() }), C.rel_why) + '<div class="f-answers st">' +
          C.rels.map(function (r) { return '<button class="f-opt" data-v="' + r[0] + '" aria-pressed="' + (S.rel === r[0]) + '"><span>' + esc(r[1]) + "</span>" + I.check + "</button>"; }).join("") + "</div></div>",
        bind: function (el) {
          el.querySelectorAll(".f-opt").forEach(function (b) {
            b.addEventListener("click", function () {
              el.querySelectorAll(".f-opt").forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
              S.rel = b.dataset.v; save(); clearTimers(); later(next, 250);
            });
          });
        }
      };
    },
    goals: function () {
      return {
        html: '<div class="f-body">' + head(C.goals_title, C.goals_why) + '<div class="f-answers f-grid st">' +
          C.goals.map(function (t, i) { var o = S.goals.indexOf(i); return '<button class="f-opt" data-v="' + i + '" aria-pressed="' + (o >= 0) + '"><em>' + (o + 1) + "</em><span>" + esc(t) + "</span></button>"; }).join("") +
          "</div></div>" + foot(btn(C.cont, S.goals.length ? "" : "disabled")),
        bind: function (el) {
          var b = el.querySelector("[data-next]");
          function paint() {
            el.querySelectorAll(".f-opt").forEach(function (x) { var o = S.goals.indexOf(+x.dataset.v); x.setAttribute("aria-pressed", o >= 0); x.querySelector("em").textContent = o + 1; });
            b.disabled = !S.goals.length;
          }
          el.querySelectorAll(".f-opt").forEach(function (x) {
            x.addEventListener("click", function () { var v = +x.dataset.v, o = S.goals.indexOf(v); if (o >= 0) S.goals.splice(o, 1); else S.goals.push(v); save(); paint(); });
          });
          onNext(el);
        }
      };
    },
    name: function () { return textStep(C.name_title, C.name_why, C.name_hint, "n1"); },
    them_name: function () { return textStep(C.them_name_title, C.them_name_why, C.them_name_hint, "n2"); },
    date: function () { return dateStep(C.date_title, C.date_why, "d1"); },
    them_date: function () { return dateStep(f(C.them_date_title, { name: them() }), C.them_date_why, "d2"); },
    time: function () { return timeStep(C.time_title, C.time_why, "t1"); },
    them_time: function () { return timeStep(f(C.them_time_title, { name: them() }), C.them_time_why, "t2"); },
    place: function () { return placeStep(C.place_title, C.place_why, "p1"); },
    them_place: function () { return placeStep(f(C.them_place_title, { name: them() }), C.them_place_why, "p2"); },
    method: function () {
      var icons = [I.compass, I.pair, I.shield];
      return {
        html: '<div class="f-body">' + '<h1 class="f-title st">' + esc(C.method_title) + '</h1><div class="f-method">' +
          C.method.map(function (r, i) { return '<div class="st">' + icons[i] + "<div><b>" + esc(r[0]) + "</b><p>" + esc(r[1]) + "</p></div></div>"; }).join("") +
          "</div></div>" + foot(btn(C.cont)),
        bind: function (el) { onNext(el); }
      };
    },
    reading: function () {
      return {
        noBack: true,
        html: '<div class="f-body f-center"><h1 class="f-title st">' + esc(C.reading_title) + "</h1>" + wheelSvg() + '<div class="f-lines" aria-live="polite"></div></div>',
        bind: function (el) {
          var R = compute(), lines = el.querySelector(".f-lines"), seq = [];
          function pointLine(c, k) { return [GLYPHS[Astro.sign(c[k])], f("{point} {degrees} {sign}", { point: C.points[k], degrees: deg(c[k]), sign: C.signs[Astro.sign(c[k])] })]; }
          [[R.a, S.d1, "a"], [R.b, S.d2, "b"]].forEach(function (p, idx) {
            seq.push(["✦", (idx ? them() + ": " : "") + f(C.reading_placing, { when: fmtDate(p[1]) })]);
            seq.push(pointLine(p[0], "sun"));
            seq.push(pointLine(p[0], "moon"));
            seq.push(p[0].asc == null ? ["◌", C.reading_rising_needs] : pointLine(p[0], "asc"));
          });
          seq.push(["✦", f(C.reading_comparing, { name: them() })]);
          seq.push(["✦", f(C.reading_found, { count: R.aspects.length })]);
          seq.push(["✦", C.reading_writing]);
          placeWheel(el, R);
          var dots = el.querySelectorAll(".pl"), chords = el.querySelectorAll(".ch");
          seq.forEach(function (s, i) {
            later(function () {
              var d = document.createElement("div");
              d.innerHTML = '<span class="g">' + s[0] + "︎</span><span>" + esc(s[1]) + "</span>";
              lines.appendChild(d);
              while (lines.children.length > 6) lines.removeChild(lines.firstChild);
              dots.forEach(function (x, j) { if (j < (i + 1) * 2) x.classList.add("on"); });
              if (i >= seq.length - 3) chords.forEach(function (x) { x.classList.add("on"); });
            }, 900 + i * 1050);
          });
          later(function () { history.replaceState({ step: "reveal" }, "", "#reveal"); go("reveal", { pop: true }); }, 900 + seq.length * 1050 + 1200);
        }
      };
    },
    reveal: function () {
      var R = compute(), keys = ["sun", "moon", "asc", "venus", "mars"];
      function cell(c, k, hasTime) {
        if (c[k] == null) return '<span class="na">' + esc(C.dash) + "</span>";
        var approx = (k === "moon" && !c.moonSure) ? " ≈" : "";
        return g(Astro.sign(c[k])) + esc(C.signs[Astro.sign(c[k])]) + approx;
      }
      var top = R.top, a1 = S.n1 || C.you, a2 = them();
      var topText = top ? f("{pa} ({na}) {and} {pb} ({nb}) {m}", { pa: C.points[top.a], na: a1, and: LANG === "es" ? "y" : (LANG === "cs" ? "a" : "and"), pb: C.points[top.b], nb: a2, m: C.aspects[top.type] }) : "";
      var key = [ELEM[Astro.sign(R.a.sun) % 4], ELEM[Astro.sign(R.b.sun) % 4]].sort().join("");
      var anyApprox = !R.a.moonSure || !R.b.moonSure;
      return {
        html: '<div class="f-body">' +
          '<div class="f-label st">' + esc(C.reveal_label) + '</div><h1 class="f-title st" style="margin-top:8px">' + esc(f(C.reveal_title, { name: a2 })) + "</h1>" +
          '<div class="f-table st"><div class="f-row"><span></span><span>' + esc(a1) + "</span><span>" + esc(a2) + "</span></div>" +
          keys.map(function (k) { return '<div class="f-row"><span class="k">' + esc(C.points[k]) + '</span><span class="v">' + cell(R.a, k) + '</span><span class="v">' + cell(R.b, k) + "</span></div>"; }).join("") + "</div>" +
          (anyApprox ? '<p class="f-tiny st">' + esc(C.approx) + "</p>" : "") +
          (top ? '<div class="f-card st"><div class="f-label">' + esc(C.strongest) + "</div><p>" + esc(topText) + "</p><small>" + esc(C.aspect_names[top.type]) + " · " + top.orb.toFixed(1).replace(".", LANG === "en" ? "." : ",") + "°</small></div>" : "") +
          '<div class="f-card st"><div class="f-label">' + esc(C.bond_title) + "</div><p>" + esc(C.pairs[key]) + "</p>" +
          (R.aspects.length > 1 ? "<small>" + esc(f(C.more_aspects, { count: R.aspects.length - 1 })) + "</small>" : "") + "</div>" +
          '<div class="f-locked st"><div class="f-label">' + esc(C.locked_title) + "</div>" +
          C.locked.map(function (t) { return '<div class="f-lock">' + I.lock + "<b>" + esc(t) + "</b><span aria-hidden=\"true\">" + esc(C.locked_filler) + "</span></div>"; }).join("") +
          "</div></div>" + foot('<button class="f-btn shine" data-next>' + esc(C.unlock) + "</button>"),
        bind: function (el) { onNext(el); }
      };
    },
    paywall: function () {
      // Plans: live from RevenueCat Web Billing when CFG.rc.apiKey is set, else CFG prices (purchase then continues in the app).
      var P = { yearly: { amount: CFG.yearly, price: money(CFG.yearly), trial: 7 }, monthly: { amount: CFG.monthly, price: money(CFG.monthly), trial: 0 }, live: false };
      var busy = false;
      function trialOf(pkg) {
        var ph = pkg && pkg.product && (pkg.product.freeTrialPhase || (pkg.product.defaultSubscriptionOption && pkg.product.defaultSubscriptionOption.trial));
        var d = ph && ph.periodDuration && /^P(\d+)([DWM])$/.exec(ph.periodDuration);
        return d ? +d[1] * { D: 1, W: 7, M: 30 }[d[2]] : 0;
      }
      function fromPkg(pkg) {
        var pr = pkg.product.price;
        return { pkg: pkg, amount: pr.amountMicros / 1e6, price: pr.formattedPrice, currency: pr.currency, trial: trialOf(pkg) };
      }
      function render(el) {
        var y = P.yearly, mo = P.monthly, yearly = S.plan === "yearly" || !mo, cur = P.live ? y.currency : CFG.currency;
        var fmt = function (n) { return new Intl.NumberFormat(CFG.locale, { style: "currency", currency: cur, maximumFractionDigits: cur === "CZK" ? 0 : 2 }).format(n); };
        var saving = mo ? Math.floor((1 - y.amount / (mo.amount * 12)) * 100) : 0;
        var yCard = el.querySelector('[data-plan=yearly]'), mCard = el.querySelector('[data-plan=monthly]');
        yCard.querySelector("b").textContent = f(C.per_year, { price: y.price });
        yCard.querySelector("span").textContent = saving >= 10 ? f(C.yearly_small, { perMonth: fmt(cur === "CZK" ? Math.round(y.amount / 12) : y.amount / 12), percent: pct(saving) }) : fmt(y.amount / 12);
        var badge = yCard.querySelector("em"); badge.hidden = !y.trial; badge.textContent = y.trial ? plural(C.badge_free, y.trial) : "";
        yCard.classList.toggle("badge", !!y.trial);
        mCard.hidden = !mo;
        if (mo) mCard.querySelector("b").textContent = f(C.per_month, { price: mo.price });
        el.querySelectorAll(".f-plan").forEach(function (p) { p.setAttribute("aria-checked", p.dataset.plan === (yearly ? "yearly" : "monthly")); });
        var tl = el.querySelector(".f-timeline"), showTl = yearly && y.trial > 0;
        tl.style.display = showTl ? "" : "none";
        if (showTl) {
          tl.querySelector("[data-remind]").textContent = plural(C.tl_in, Math.max(1, y.trial - 2));
          tl.querySelector("[data-charge]").textContent = plural(C.tl_in, y.trial);
          tl.querySelector("[data-charge-text]").textContent = f(C.tl_charge_text, { price: y.price });
        }
        var buy = el.querySelector("[data-buy]");
        buy.disabled = busy;
        buy.textContent = yearly ? (y.trial ? plural(C.cta_trial, y.trial) : f(C.cta_yearly_paid, { price: y.price })) : f(C.cta_monthly, { price: mo.price });
        el.querySelector(".f-under").innerHTML = yearly
          ? (y.trial ? f(esc(plural(C.under_trial, y.trial)), { price: "<b>" + esc(y.price) + "</b>" }) : f(esc(C.under_yearly_paid), { price: "<b>" + esc(y.price) + "</b>" }))
          : f(esc(C.under_monthly), { price: "<b>" + esc(mo.price) + "</b>" });
      }
      return {
        html: '<div class="f-body"><div class="f-label f-center st">' + esc(C.pw_label) + '</div><h1 class="f-pw-title st">' + esc(f(C.pw_title, { name: them() })) + "</h1>" +
          '<ul class="f-feats st">' + C.pw_features.map(function (t) { return "<li>" + I.star + "<span>" + esc(f(t, { name: them() })) + "</span></li>"; }).join("") +
          '<li class="free">' + I.check + "<span>" + esc(C.pw_free) + "</span></li></ul>" +
          '<div class="f-plans st" role="radiogroup">' +
          '<button class="f-plan big" role="radio" data-plan="yearly"><em hidden></em><div><small>' + esc(C.plan_yearly) + "</small><b></b><span></span></div><i></i></button>" +
          '<button class="f-plan" role="radio" data-plan="monthly"><div><small>' + esc(C.plan_monthly) + "</small><b></b><span>" + esc(C.monthly_small) + "</span></div><i></i></button></div>" +
          '<div class="f-timeline st">' +
          '<div class="f-tl"><b>' + esc(C.tl_today) + "</b><span>" + esc(C.tl_today_text) + "</span></div>" +
          '<div class="f-tl"><b data-remind></b><span>' + esc(C.tl_remind_text) + "</span></div>" +
          '<div class="f-tl"><b data-charge></b><span data-charge-text></span></div></div></div>' +
          '<div class="f-foot st"><div class="f-commit">' + I.check + esc(C.no_commit) + "</div>" +
          '<button class="f-btn shine" data-buy></button><p class="f-under"></p><p class="f-under f-err" hidden>' + esc(C.failed) + "</p>" +
          '<p class="f-legal"><a href="' + CFG.terms + '">' + esc(C.terms_w) + '</a> · <a href="' + CFG.privacy + '">' + esc(C.privacy_w) + "</a></p></div>",
        bind: function (el) {
          var err = el.querySelector(".f-err");
          el.querySelectorAll(".f-plan").forEach(function (p) { p.addEventListener("click", function () { S.plan = p.dataset.plan; save(); render(el); }); });
          el.querySelector("[data-buy]").addEventListener("click", function () {
            var plan = P[S.plan] || P.yearly;
            if (!P.live || !plan.pkg) { go("app"); return; }
            busy = true; err.hidden = true; render(el);
            RC.purchases.purchase({ rcPackage: plan.pkg, selectedLocale: LANG }).then(function (res) {
              S.redeemUrl = res && res.redemptionInfo && res.redemptionInfo.redeemUrl || null; S.paid = true; save();
              go("done");
            }).catch(function (e) {
              busy = false; render(el);
              if (!(e && RC.mod && e.errorCode === RC.mod.ErrorCode.UserCancelledError)) err.hidden = false;
            });
          });
          render(el);
          if (CFG.rc && CFG.rc.apiKey) {
            busy = true; el.querySelector("[data-buy]").textContent = C.loading; el.querySelector("[data-buy]").disabled = true;
            loadRC().then(function (offering) {
              var pk = offering.availablePackages || [];
              var y = offering.annual || pk.filter(function (x) { return x.packageType === "$rc_annual"; })[0];
              var m = offering.monthly || pk.filter(function (x) { return x.packageType === "$rc_monthly"; })[0];
              if (!y && !m) throw new Error("no packages");
              P = { yearly: fromPkg(y || m), monthly: y && m ? fromPkg(m) : null, live: true };
              if (!y) S.plan = "yearly";
            }).catch(function () { /* keep config prices; buying continues in the app */ })
              .then(function () { busy = false; if (el.isConnected) render(el); });
          }
        }
      };
    },
    done: function () {
      var mobile = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
      return {
        noBack: true,
        html: '<div class="f-body f-center"><div class="f-pair st f-glow"><img src="' + CFG.icon + '" alt="" width="96" height="96" style="border-radius:22px"></div>' +
          '<div class="f-label st">' + esc(C.pw_label) + '</div><h1 class="f-pw-title st">' + esc(C.done_title) + '</h1><p class="f-why st" style="font-size:17px;line-height:25px">' + esc(C.done_sub) + "</p>" +
          '<ol class="f-steps st"><li><b>' + esc(C.done_s1) + "</b>" + document.getElementById("store-buttons").innerHTML + "</li>" +
          '<li><b>' + esc(C.done_s2) + "</b>" +
          (S.redeemUrl ? (mobile ? '<a class="f-btn shine" href="' + esc(S.redeemUrl) + '">' + esc(C.done_open) + "</a>"
            : '<p class="f-why">' + esc(C.done_desktop) + '</p><div class="f-qr" aria-label="QR"></div><a class="f-link" href="' + esc(S.redeemUrl) + '">' + esc(C.done_open) + "</a>") : "") +
          '</li></ol><p class="f-tiny st">' + esc(C.done_expiry) + "</p></div>",
        bind: function (el) {
          var box = el.querySelector(".f-qr");
          if (box && S.redeemUrl) {
            import("https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/+esm").then(function (m) {
              var qr = (m.default || m)(0, "M"); qr.addData(S.redeemUrl); qr.make();
              box.innerHTML = qr.createSvgTag({ cellSize: 5, margin: 3, scalable: true });
            }).catch(function () {});
          }
        }
      };
    },
    app: function () {
      return {
        html: '<div class="f-body f-center"><div class="f-pair st f-glow"><img src="' + CFG.icon + '" alt="" width="96" height="96" style="border-radius:22px"></div>' +
          '<h1 class="f-pw-title st">' + esc(C.app_title) + '</h1><p class="f-why st" style="font-size:17px;line-height:25px">' + esc(C.app_sub) + "</p>" +
          '<div class="f-stores st">' + document.getElementById("store-buttons").innerHTML + "</div></div>"
      };
    }
  };

  function textStep(title, why, hint, k, after) {
    return {
      html: '<div class="f-body">' + head(title, why) + '<div class="f-answers st"><input class="f-input" maxlength="40" autocomplete="off" autocapitalize="words" placeholder="' + esc(hint) + '" value="' + esc(S[k] || "") + '"></div></div>' + foot(btn(C.cont, S[k] ? "" : "disabled")),
      bind: function (el) {
        var inp = el.querySelector("input"), b = el.querySelector("[data-next]");
        inp.addEventListener("input", function () { S[k] = inp.value.trim(); save(); b.disabled = !S[k]; });
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter" && S[k]) { if (after) after(); next(); } });
        setTimeout(function () { inp.focus(); }, 650);
        onNext(el, function () { if (after) after(); next(); });
      }
    };
  }
  function dateStep(title, why, k) {
    return {
      html: '<div class="f-body">' + head(title, why) + '<div class="f-answers st"><input class="f-input" type="date" min="1920-01-01" max="2026-12-31" value="' + esc(S[k] || "") + '"></div></div>' + foot(btn(C.cont, S[k] ? "" : "disabled")),
      bind: function (el) {
        var inp = el.querySelector("input"), b = el.querySelector("[data-next]");
        inp.addEventListener("input", function () { S[k] = inp.value; save(); b.disabled = !S[k]; });
        onNext(el);
      }
    };
  }
  function timeStep(title, why, k) {
    var u = k + "u";
    return {
      html: '<div class="f-body">' + head(title, why) + '<div class="f-answers st"><input class="f-input" type="time" value="' + esc(S[k] || "12:00") + '"><div class="f-slot"></div></div></div>' +
        foot(btn(C.cont), '<button class="f-quiet" data-unknown>' + esc(C.time_unknown) + "</button>"),
      bind: function (el) {
        var inp = el.querySelector("input"), slot = el.querySelector(".f-slot"), unk = el.querySelector("[data-unknown]");
        function paint() {
          inp.classList.toggle("dim", !!S[u]); unk.hidden = !!S[u];
          slot.innerHTML = S[u] ? '<p class="f-note">' + esc(C.time_note) + ' <button class="f-link" data-have>' + esc(C.time_have) + "</button></p>" : "";
          var h = slot.querySelector("[data-have]"); if (h) h.addEventListener("click", function () { S[u] = false; save(); paint(); });
        }
        if (!S[k]) { S[k] = "12:00"; }
        inp.addEventListener("input", function () { S[k] = inp.value; S[u] = false; save(); paint(); });
        inp.addEventListener("focus", function () { if (S[u]) { S[u] = false; save(); paint(); } });
        unk.addEventListener("click", function () { S[u] = true; save(); paint(); });
        paint(); onNext(el);
      }
    };
  }
  function placeStep(title, why, k) {
    var u = k + "u";
    return {
      html: '<div class="f-body">' + head(title, why) + '<div class="f-answers st"><div class="f-field"><input class="f-input" type="search" autocomplete="off" placeholder="' + esc(C.place_hint) + '" value="' + esc(S[k] ? S[k].label : "") + '"></div>' +
        '<p class="f-helper">' + esc(C.place_helper) + '</p><div class="f-results" role="listbox"></div><div class="f-slot"></div></div></div>' +
        foot(btn(C.cont, (S[k] || S[u]) ? "" : "disabled"), '<button class="f-quiet" data-unknown>' + esc(C.place_unknown) + "</button>"),
      bind: function (el) {
        var inp = el.querySelector("input"), res = el.querySelector(".f-results"), slot = el.querySelector(".f-slot"), unk = el.querySelector("[data-unknown]"), b = el.querySelector("[data-next]");
        var t = null, seq = 0;
        function paint() {
          inp.classList.toggle("dim", !!S[u]); unk.hidden = !!S[u]; b.disabled = !(S[k] || S[u]);
          slot.innerHTML = S[u] ? '<p class="f-note">' + esc(C.place_note) + ' <button class="f-link" data-have>' + esc(C.place_have) + "</button></p>" : "";
          var h = slot.querySelector("[data-have]"); if (h) h.addEventListener("click", function () { S[u] = false; save(); paint(); inp.focus(); });
        }
        function search(q) {
          var my = ++seq;
          fetch("https://geocoding-api.open-meteo.com/v1/search?count=6&format=json&language=" + LANG + "&name=" + encodeURIComponent(q))
            .then(function (r) { return r.json(); })
            .then(function (d) {
              if (my !== seq) return;
              var list = (d.results || []).filter(function (x) { return x.timezone; });
              if (!list.length) { res.innerHTML = '<p class="f-helper">' + esc(f(C.place_none, { query: q })) + "</p>"; return; }
              res.innerHTML = list.map(function (x, i) {
                return '<button class="f-opt" data-i="' + i + '"><span>' + esc(x.name) + "<small>" + esc([x.admin1, x.country].filter(Boolean).join(", ")) + "</small></span></button>";
              }).join("");
              res.querySelectorAll(".f-opt").forEach(function (o) {
                o.addEventListener("click", function () {
                  var x = list[+o.dataset.i];
                  S[k] = { label: x.name + (x.country ? ", " + x.country : ""), lat: x.latitude, lon: x.longitude, tz: x.timezone }; S[u] = false; save();
                  inp.value = S[k].label; res.innerHTML = ""; paint();
                });
              });
            })
            .catch(function () { if (my === seq) res.innerHTML = '<p class="f-helper">' + esc(C.place_offline) + "</p>"; });
        }
        inp.addEventListener("input", function () {
          S[k] = null; S[u] = false; save(); paint();
          clearTimeout(t); var q = inp.value.trim();
          if (q.length < 2) { res.innerHTML = ""; return; }
          t = setTimeout(function () { search(q); }, 300);
        });
        unk.addEventListener("click", function () { S[u] = true; S[k] = null; inp.value = ""; res.innerHTML = ""; save(); paint(); });
        paint(); onNext(el);
      }
    };
  }

  // ---------- charts ----------
  function compute() {
    // No place: noon / the given time in this browser's time zone, no ascendant (same rule as the app).
    var here = { tz: Intl.DateTimeFormat().resolvedOptions().timeZone };
    var a = Astro.chart({ date: S.d1, time: S.t1u ? null : S.t1, place: (!S.p1u && S.p1) || here });
    var b = Astro.chart({ date: S.d2, time: S.t2u ? null : S.t2, place: (!S.p2u && S.p2) || here });
    if (!a.moonSure && !S.t1u) a.moonSure = true;
    if (!b.moonSure && !S.t2u) b.moonSure = true;
    var aspects = Astro.synastry(a, b, ["sun", "moon", "venus", "mars", "asc"]);
    var soft = aspects.filter(function (x) { return x.type === "trine" || x.type === "sextile" || x.type === "conjunction"; });
    return { a: a, b: b, aspects: aspects, top: soft[0] || aspects[0] || null };
  }
  function wheelSvg() {
    var s = '<svg class="f-wheel st" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="96" fill="none" stroke="#D4B26A" stroke-opacity=".5"/>' +
      '<circle cx="100" cy="100" r="76" fill="none" stroke="#D4B26A" stroke-opacity=".25"/><circle cx="100" cy="100" r="44" fill="none" stroke="#C9B6F2" stroke-opacity=".2"/>';
    for (var i = 0; i < 12; i++) {
      var an = (i * 30) * Math.PI / 180;
      s += '<line x1="' + (100 + 76 * Math.cos(an)).toFixed(1) + '" y1="' + (100 + 76 * Math.sin(an)).toFixed(1) + '" x2="' + (100 + 96 * Math.cos(an)).toFixed(1) + '" y2="' + (100 + 96 * Math.sin(an)).toFixed(1) + '" stroke="#D4B26A" stroke-opacity=".3"/>';
      var gm = (i * 30 + 15) * Math.PI / 180;
      s += '<text x="' + (100 + 86 * Math.cos(gm)).toFixed(1) + '" y="' + (100 - 86 * Math.sin(gm)).toFixed(1) + '" class="g" font-size="9" fill="#D4B26A" fill-opacity=".8" text-anchor="middle" dominant-baseline="central">' + GLYPHS[i] + "︎</text>";
    }
    return s + '<g class="chords"></g><g class="dots"></g></svg>';
  }
  function xy(lon, r) { var an = lon * Math.PI / 180; return [100 + r * Math.cos(an), 100 - r * Math.sin(an)]; }
  function placeWheel(el, R) {
    var dots = el.querySelector(".dots"), chords = el.querySelector(".chords"), html = "", ch = "";
    ["sun", "moon", "asc", "venus", "mars"].forEach(function (k) {
      [[R.a, "#F2C46E", 66], [R.b, "#C9B6F2", 56]].forEach(function (p) {
        if (p[0][k] == null) return; var c = xy(p[0][k], p[2]);
        html += '<circle class="pl" cx="' + c[0].toFixed(1) + '" cy="' + c[1].toFixed(1) + '" r="3.2" fill="' + p[1] + '"/>';
      });
    });
    R.aspects.slice(0, 5).forEach(function (x) {
      var p = xy(R.a[x.a], 44), q = xy(R.b[x.b], 44);
      ch += '<line class="ch" x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" stroke="' + (x.type === "square" || x.type === "opposition" ? "#C9B6F2" : "#E9B860") + '" stroke-opacity=".7"/>';
    });
    dots.innerHTML = html; chords.innerHTML = ch;
  }

  // ---------- start ----------
  var start = S.paid ? "done" : location.hash.slice(1);
  var valid = start && STEPS[start] && (path().indexOf(start) >= 0 || start === "done") && start !== "reading" && S.d1 && S.d2;
  if (!(S.d1 && S.d2) && S.fromMatch) S.fromMatch = false;
  history.replaceState({ step: valid ? start : "intro" }, "", "#" + (valid ? start : "intro"));
  go(valid ? start : "intro", { pop: true });
})();
