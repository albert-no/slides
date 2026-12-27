/* rr-plot.js — histogram SVG builder shared by generate-figures.js (static slide figure)
 * and 03-uncertainty.html (live view), so both draw the same axes, bins and markers.
 * Depends on rr-math.js (window.RRMath in the browser, require() in Node).
 * Output: an SVG string with viewBox width 1080, so <text> font sizes equal rendered px
 * when the figure is shown 1080 px wide.
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) { module.exports = factory(require('./rr-math.js')); }
  else { root.RRPlot = factory(root.RRMath); }
}(this, function (M) {
  'use strict';

  var W = 1080, X0 = 170, X1 = 1050, LO = -0.5, HI = 1.5;
  var PANEL_H = 118, GAP = 40, TOP = 32;
  var BLUE = '#003876', GRAY = '#666666', SHADE = '#eef0f3', RED = '#d94040';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function xOf(v) { return X0 + (v - LO) / (HI - LO) * (X1 - X0); }
  function fmt(v) { return Math.round(v * 100) / 100; }

  /* opts: { series: [{ n, counts }], p, idPrefix, annotate (bool), desc (string) } */
  function histogramSVG(opts) {
    var series = opts.series, p = opts.p, id = opts.idPrefix || 'rrh';
    var edges = M.binEdges();
    var hists = series.map(function (s) { return M.histogram(s.counts, s.n); });
    var maxRel = 0;
    hists.forEach(function (h, i) {
      var m = series[i].counts.length;
      h.forEach(function (c) { maxRel = Math.max(maxRel, c / m); });
    });
    var yMax = Math.max(0.05, Math.ceil(maxRel / 0.05) * 0.05);   // common scale, 5-point steps
    var H = TOP + series.length * PANEL_H + (series.length - 1) * GAP + 80;
    var axisY = TOP + series.length * PANEL_H + (series.length - 1) * GAP;
    var o = [];
    o.push('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-labelledby="' + id + '-t ' + id + '-d" font-family="Yonsei, Noto Sans, Arial, sans-serif">');
    o.push('<title id="' + id + '-t">' + esc(opts.title || 'Histogram of raw estimates of p from repeated simulated surveys') + '</title>');
    o.push('<desc id="' + id + '-d">' + esc(opts.desc || '') + '</desc>');
    o.push('<defs><pattern id="' + id + '-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
           '<rect width="8" height="8" fill="#ffffff"/><rect width="4" height="8" fill="' + RED + '"/></pattern></defs>');
    // out-of-range regions (estimate < 0 or > 1), shared by all panels
    o.push('<rect x="' + xOf(LO) + '" y="' + (TOP - 8) + '" width="' + (xOf(0) - xOf(LO)) + '" height="' + (axisY - TOP + 8) + '" fill="' + SHADE + '"/>');
    o.push('<rect x="' + xOf(1) + '" y="' + (TOP - 8) + '" width="' + (xOf(HI) - xOf(1)) + '" height="' + (axisY - TOP + 8) + '" fill="' + SHADE + '"/>');
    o.push('<text x="' + ((xOf(LO) + xOf(0)) / 2) + '" y="' + (axisY - 14) + '" font-size="20" fill="' + GRAY + '" text-anchor="middle">below 0%</text>');
    o.push('<text x="' + ((xOf(1) + xOf(HI)) / 2) + '" y="' + (axisY - 14) + '" font-size="20" fill="' + GRAY + '" text-anchor="middle">above 100%</text>');

    series.forEach(function (s, i) {
      var top = TOP + i * (PANEL_H + GAP), base = top + PANEL_H, m = s.counts.length;
      var h = hists[i];
      // panel label in the left margin
      o.push('<text x="' + (X0 - 16) + '" y="' + (top + 46) + '" font-size="25" font-weight="700" fill="' + BLUE + '" text-anchor="end">n = ' + s.n + '</text>');
      o.push('<text x="' + (X0 - 16) + '" y="' + (top + 76) + '" font-size="20" fill="' + GRAY + '" text-anchor="end">' + m + ' surveys</text>');
      // y reference: top gridline with its value
      o.push('<line x1="' + X0 + '" y1="' + top + '" x2="' + X1 + '" y2="' + top + '" stroke="#d9e1ea" stroke-width="1" stroke-dasharray="4 4"/>');
      o.push('<text x="' + (X1 + 0) + '" y="' + (top - 4) + '" font-size="20" fill="' + GRAY + '" text-anchor="end">' + Math.round(yMax * 100) + '% of surveys</text>');
      var exact1 = M.exactOneCount(s.counts, s.n);   // in-range share of bin 75
      for (var j = 0; j < h.length; j++) {
        if (!h[j]) { continue; }
        var x = xOf(edges[j]), w = xOf(edges[j + 1]) - x;
        var inCount = (j >= 25 && j < 75) ? h[j] : (j === 75 ? exact1 : 0);
        var outCount = h[j] - inCount;
        var hIn = inCount / m / yMax * PANEL_H, hOut = outCount / m / yMax * PANEL_H;
        if (inCount) {
          o.push('<rect x="' + fmt(x + 0.5) + '" y="' + fmt(base - hIn) + '" width="' + fmt(Math.max(1, w - 1)) + '" height="' + fmt(hIn) + '" fill="' + BLUE + '"/>');
        }
        if (outCount) {
          o.push('<rect x="' + fmt(x + 0.5) + '" y="' + fmt(base - hIn - hOut) + '" width="' + fmt(Math.max(1, w - 1)) + '" height="' + fmt(hOut) +
                 '" fill="url(#' + id + '-hatch)" stroke="' + RED + '" stroke-width="1"/>');
        }
      }
      o.push('<line x1="' + X0 + '" y1="' + base + '" x2="' + X1 + '" y2="' + base + '" stroke="#1a1a1a" stroke-width="1.5"/>');
      if (opts.annotate) {
        var sm = M.summarize(s.counts, s.n, p);
        var ax = p >= 0.5 ? xOf(-0.45) : xOf(0.55);
        o.push('<text x="' + ax + '" y="' + (top + 40) + '" font-size="21" fill="#1a1a1a">middle 90%: ' + esc(M.pct(sm.q05)) + ' to ' + esc(M.pct(sm.q95)) + '</text>');
        o.push('<text x="' + ax + '" y="' + (top + 72) + '" font-size="21" fill="' + RED + '">outside 0–100%: ' + esc(M.pct(sm.shareOutside, 1)) + '</text>');
      }
    });
    // true-p marker across all panels
    if (M.isProbability(p)) {
      var px = fmt(xOf(p));
      o.push('<line x1="' + px + '" y1="' + (TOP - 8) + '" x2="' + px + '" y2="' + axisY + '" stroke="#2e8b57" stroke-width="3" stroke-dasharray="8 5"/>');
      o.push('<text x="' + px + '" y="' + (axisY + 68) + '" font-size="21" font-weight="700" fill="#2e8b57" text-anchor="middle">true p = ' + esc(M.pct(p)) + ' (simulation input)</text>');
    }
    // shared x axis
    [-0.5, 0, 0.25, 0.5, 0.75, 1, 1.25, 1.5].forEach(function (t) {
      o.push('<line x1="' + xOf(t) + '" y1="' + axisY + '" x2="' + xOf(t) + '" y2="' + (axisY + 8) + '" stroke="#1a1a1a" stroke-width="1.5"/>');
      o.push('<text x="' + xOf(t) + '" y="' + (axisY + 32) + '" font-size="21" fill="#1a1a1a" text-anchor="middle">' + esc(M.pct(t)) + '</text>');
    });
    o.push('<text x="' + (X0 - 44) + '" y="' + (axisY + 32) + '" font-size="20" fill="' + GRAY + '" text-anchor="end">estimate</text>');
    o.push('</svg>');
    return o.join('\n');
  }

  return { histogramSVG: histogramSVG, xOf: xOf };
}));
