/* "Are we a match?" — runs entirely in the browser, nothing is stored or sent. */
(function () {
  var root = document.getElementById("match");
  if (!root) return;
  var T = JSON.parse(document.getElementById("match-copy").textContent);
  var form = root.querySelector("form");
  var out = root.querySelector(".match-result");
  var GLYPHS = "♈♉♊♋♌♍♎♏♐♑♒♓";
  // Sun-sign start dates (month, day) for Aries..Pisces
  var STARTS = [[3,21],[4,20],[5,21],[6,21],[7,23],[8,23],[9,23],[10,23],[11,22],[12,22],[1,20],[2,19]];
  var ELEM = ["F", "E", "A", "W"]; // fire, earth, air, water by index % 4
  var BASE = { FF: 90, EE: 89, AA: 90, WW: 92, AF: 94, EW: 95, EF: 80, FW: 78, AE: 79, AW: 81 };

  function sign(m, d) {
    for (var i = 11; i >= 0; i--) {
      var s = STARTS[i];
      if (m === s[0] && d >= s[1]) return i;
    }
    // before the start date in its month -> previous sign
    for (var j = 0; j < 12; j++) if (STARTS[j][0] === m) return (j + 11) % 12;
    return 0;
  }
  function parse(v) {
    var p = (v || "").split("-");
    return p.length === 3 ? sign(+p[1], +p[2]) : -1;
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  // The full report lives in the app: send phones to their store, everyone else to the download section.
  function storeLink() {
    var ua = navigator.userAgent;
    if (/iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1)) return T.ios;
    if (/Android/.test(ua)) return T.android;
    return "#download";
  }
  function g(i) { return '<span class="g">' + GLYPHS[i] + "︎</span>"; }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var a = parse(form.d1.value), b = parse(form.d2.value);
    if (a < 0 || b < 0) { out.innerHTML = '<p class="match-hint">' + esc(T.need) + "</p>"; out.hidden = false; return; }
    var key = [ELEM[a % 4], ELEM[b % 4]].sort().join("");
    var score = BASE[key] + ((a * 7 + b * 7 + a * b) % 5);
    var bars = [score + ((a + 2 * b) % 6) - 2, score + ((2 * a + b) % 7) - 4, score - ((a + b) % 9)].map(function (v) { return Math.max(68, Math.min(99, v)); });
    var n1 = form.n1.value.trim() || T.you, n2 = form.n2.value.trim() || T.them;
    out.innerHTML =
      '<div class="card couple match-card">' +
        '<div class="label">AstroDiary</div>' +
        '<div class="pair"><span class="orb">' + g(a) + '</span><span class="amp">&amp;</span><span class="orb l">' + g(b) + "</span></div>" +
        '<div class="names">' + esc(n1) + " &amp; " + esc(n2) + "</div>" +
        '<div class="signs muted">' + esc(T.signs[a]) + " · " + esc(T.signs[b]) + "</div>" +
        '<div class="score">' + score + " %</div>" +
        '<p class="quote">' + esc(T.pairs[key]) + "</p>" +
        '<div class="bars">' + T.bars.map(function (name, i) {
          return '<div class="bar"><span>' + esc(name) + '</span><span class="muted">' + bars[i] + ' %</span><i style="--v:' + bars[i] + '%"></i></div>';
        }).join("") + "</div>" +
        '<a class="btn-gold btn-wide" data-full href="' + storeLink() + '">' + esc(T.full) + ' <span aria-hidden="true">&#8594;</span></a>' +
      "</div>" +
      '<p class="match-note">' + esc(T.note) + "</p>";
    out.hidden = false;
    out.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });
})();
