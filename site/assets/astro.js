/* Lightweight astronomy for the web teaser: Sun, Moon, Mercury..Saturn and the Ascendant.
 * Planets: JPL "Approximate Positions of the Planets" Keplerian elements (valid 1800–2050, < 1° here).
 * Moon: truncated Meeus series (~0.3°). Good enough for signs; the app computes exact positions. */
(function (global) {
  var D2R = Math.PI / 180, R2D = 180 / Math.PI;
  function norm(x) { x %= 360; return x < 0 ? x + 360 : x; }
  function sin(d) { return Math.sin(d * D2R); }
  function cos(d) { return Math.cos(d * D2R); }

  // a, e, I, L, varpi, Omega and their rates per Julian century
  var EL = {
    mercury: [0.38709927, 0.20563593, 7.00497902, 252.25032350, 77.45779628, 48.33076593, 0.00000037, 0.00001906, -0.00594749, 149472.67411175, 0.16047689, -0.12534081],
    venus:   [0.72333566, 0.00677672, 3.39467605, 181.97909950, 131.60246718, 76.67984255, 0.00000390, -0.00004107, -0.00078890, 58517.81538729, 0.00268329, -0.27769418],
    earth:   [1.00000261, 0.01671123, -0.00001531, 100.46457166, 102.93768193, 0.0, 0.00000562, -0.00004392, -0.01294668, 35999.37244981, 0.32327364, 0.0],
    mars:    [1.52371034, 0.09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891, 0.00001847, 0.00007882, -0.00813131, 19140.30268499, 0.44441088, -0.29257343],
    jupiter: [5.20288700, 0.04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909, -0.00011607, -0.00013253, -0.00183714, 3034.74612775, 0.21252668, 0.20469106],
    saturn:  [9.53667594, 0.05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448, -0.00125060, -0.00050991, 0.00193609, 1222.49362201, -0.41897216, -0.28867794]
  };

  function helio(name, T) {
    var k = EL[name];
    var a = k[0] + k[6] * T, e = k[1] + k[7] * T, I = k[2] + k[8] * T, L = k[3] + k[9] * T, w = k[4] + k[10] * T, O = k[5] + k[11] * T;
    var om = w - O, M = norm(L - w);
    if (M > 180) M -= 360;
    var E = M + R2D * e * sin(M);
    for (var i = 0; i < 8; i++) { E = E - (E - R2D * e * sin(E) - M) / (1 - e * cos(E)); }
    var xp = a * (cos(E) - e), yp = a * Math.sqrt(1 - e * e) * sin(E);
    return [
      (cos(om) * cos(O) - sin(om) * sin(O) * cos(I)) * xp + (-sin(om) * cos(O) - cos(om) * sin(O) * cos(I)) * yp,
      (cos(om) * sin(O) + sin(om) * cos(O) * cos(I)) * xp + (-sin(om) * sin(O) + cos(om) * cos(O) * cos(I)) * yp,
      (sin(om) * sin(I)) * xp + (cos(om) * sin(I)) * yp
    ];
  }

  function moon(T) {
    var Lp = 218.3164477 + 481267.88123421 * T, D = 297.8501921 + 445267.1114034 * T,
        M = 357.5291092 + 35999.0502909 * T, Mp = 134.9633964 + 477198.8675055 * T, F = 93.2720950 + 483202.0175233 * T;
    return norm(Lp + 6.289 * sin(Mp) + 1.274 * sin(2 * D - Mp) + 0.658 * sin(2 * D) + 0.214 * sin(2 * Mp) - 0.186 * sin(M)
      - 0.114 * sin(2 * F) + 0.059 * sin(2 * D - 2 * Mp) + 0.057 * sin(2 * D - M - Mp) + 0.053 * sin(2 * D + Mp)
      + 0.046 * sin(2 * D - M) + 0.041 * sin(Mp - M) - 0.035 * sin(D) - 0.030 * sin(Mp + M));
  }

  /** Offset (minutes) of an IANA zone from UTC at a given UTC instant, using the browser's tz database. */
  function tzOffset(zone, utcMs) {
    try {
      var p = {}, parts = new Intl.DateTimeFormat("en-US", { timeZone: zone, hourCycle: "h23", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit" }).formatToParts(new Date(utcMs));
      parts.forEach(function (x) { p[x.type] = +x.value; });
      return (Date.UTC(p.year, p.month - 1, p.day, p.hour % 24, p.minute) - utcMs) / 60000;
    } catch (e) { return 0; }
  }

  /**
   * chart({date:"YYYY-MM-DD", time:"HH:MM"|null, place:{lat,lon,tz}|null})
   * -> {sun, moon, mercury, venus, mars, jupiter, saturn, asc|null, moonSure}
   * Longitudes in degrees (tropical, of date).
   */
  function chart(input) {
    var d = input.date.split("-").map(Number);
    var t = input.time ? input.time.split(":").map(Number) : [12, 0];
    var localMs = Date.UTC(d[0], d[1] - 1, d[2], t[0], t[1]);
    var utcMs = localMs;
    if (input.place && input.place.tz) {
      utcMs = localMs - tzOffset(input.place.tz, localMs) * 60000;
      utcMs = localMs - tzOffset(input.place.tz, utcMs) * 60000; // settle across DST edges
    }
    var jd = utcMs / 86400000 + 2440587.5, T = (jd - 2451545.0) / 36525;
    var prec = 1.396971 * T + 0.0003086 * T * T; // J2000 ecliptic -> ecliptic of date
    var E = helio("earth", T), out = {};
    out.sun = norm(Math.atan2(-E[1], -E[0]) * R2D + prec);
    ["mercury", "venus", "mars", "jupiter", "saturn"].forEach(function (n) {
      var P = helio(n, T);
      out[n] = norm(Math.atan2(P[1] - E[1], P[0] - E[0]) * R2D + prec);
    });
    out.moon = moon(T);
    // Without a birth time the Moon can move up to ~6.5° either side of noon.
    var m1 = moon(T - 0.5 / 36525), m2 = moon(T + 0.5 / 36525);
    out.moonSure = !!input.time || Math.floor(m1 / 30) === Math.floor(m2 / 30);
    out.asc = null;
    if (input.time && input.place && input.place.lat != null) {
      var eps = 23.4392911 - 0.0130042 * T;
      var ramc = norm(280.46061837 + 360.98564736629 * (jd - 2451545.0) + input.place.lon);
      out.asc = norm(Math.atan2(cos(ramc), -(sin(ramc) * cos(eps) + Math.tan(input.place.lat * D2R) * sin(eps))) * R2D);
    }
    return out;
  }

  var ASPECTS = [["conjunction", 0, 8], ["sextile", 60, 5], ["square", 90, 6], ["trine", 120, 7], ["opposition", 180, 7]];
  /** Aspects between two charts, tightest first. */
  function synastry(a, b, keys) {
    var list = [];
    keys.forEach(function (ka) {
      keys.forEach(function (kb) {
        if (a[ka] == null || b[kb] == null) return;
        var diff = Math.abs(norm(a[ka] - b[kb])); if (diff > 180) diff = 360 - diff;
        ASPECTS.forEach(function (asp) {
          var orb = Math.abs(diff - asp[1]);
          if (orb <= asp[2]) list.push({ a: ka, b: kb, type: asp[0], orb: orb });
        });
      });
    });
    return list.sort(function (x, y) { return x.orb - y.orb; });
  }

  global.Astro = { chart: chart, synastry: synastry, sign: function (lon) { return Math.floor(norm(lon) / 30); } };
})(window);
