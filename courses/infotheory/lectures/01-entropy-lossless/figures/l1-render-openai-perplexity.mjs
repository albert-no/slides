// Overview/detail re-renders of the OpenAI "Base model log-perplexity" chart from the page's
// verbatim Vega-Lite spec. Every SVG is laid out at 1040 viewBox units wide and is shown at
// <= 1040 px on a 1280x720 slide, so viewBox units are (at most ~1:1) slide pixels.
// Type: primary (axis titles, model names, chart title) 26; ticks/annotations 21.
//   overview : whole chart, every data mark, milestone rules + labels, the shaded band and its "?";
//              model-name labels and their leader lines omitted (shown in the two details).
//   early    : x-window 2021.9-2025.55, y-window 0.72-1.02; data marks + model labels at the spec's
//              own label positions; milestone rules kept, their labels omitted; no title.
//   recent   : x-window 2025.45-2026.95, same y-window; right-hand callouts as in the spec.
// No data value, label text, label position (labelYear/labelValue/labelLink*) or domain of the
// encoded fields is edited; windows only clip.
// Usage (from a folder with vega 6 + vega-lite 6 installed):
//   node l1-render-openai-perplexity.mjs openai-perplexity-spec.json <mode> <out.svg>
import fs from 'fs'; import * as vega from 'vega'; import * as vl from 'vega-lite';
const [,, inp, mode, out] = process.argv;
let txt = fs.readFileSync(inp, 'utf8');
// The page's "blue" theme names colours theme1..theme5; these hex values are our approximation.
const theme = {theme1:'#0b2f6b', theme2:'#1d4ed8', theme4:'#64748b', theme5:'#93c5fd', theme3:'#3b82f6'};
for (const [k,v] of Object.entries(theme)) txt = txt.replaceAll(`"${k}"`, `"${v}"`);
const spec = JSON.parse(txt);
const PRIMARY = 26, ANNOT = 21, W = 1040;
spec.config = {font: 'Noto Sans, Arial, sans-serif', view: {stroke: null},
  title: {fontSize: PRIMARY, subtitleFontSize: ANNOT, anchor: 'start', frame: 'group', subtitlePadding: 4, offset: 14},
  axis: {labelFontSize: ANNOT, titleFontSize: PRIMARY, titlePadding: 12, labelPadding: 6},
  text: {fontSize: ANNOT}, point: {size: 110}};
spec.autosize = {type: 'none'};
const LABELS = ['model_label_leaders', 'right_callout_horizontal', 'right_callout_diagonal',
                'model_labels', 'right_model_labels'];
const byName = n => spec.layer.find(l => l.name === n);
let left, top, plotW, plotH, H;
if (mode === 'overview') {
  spec.layer = spec.layer.filter(l => !LABELS.includes(l.name));
  // Layout only: the left gutter holding the milestone labels, in px.
  spec.params = spec.params.map(p => p.name === 'milestoneGutter' ? {...p, value: 430} : p);
  left = 122; top = 82; plotW = W - left - 16; plotH = 268; H = top + plotH + 76;
} else {
  const [x0, x1] = mode === 'early' ? [2021.9, 2025.55] : [2025.45, 2026.95];
  delete spec.title;
  spec.encoding.x.scale.domain = [x0, x1];
  spec.encoding.y.scale.domain = [0.72, 1.02];
  spec.encoding.x.axis.values = mode === 'early' ? [2022, 2023, 2024, 2025] : [2025.5, 2026, 2026.5];
  spec.encoding.x.axis.format = mode === 'early' ? 'd' : '.1f';
  // The window band (0.68-0.70) and its "?" lie below the y-window: dropped by the crop.
  spec.layer = spec.layer.filter(l => !['window_band', 'window_label', 'milestone_labels'].includes(l.name));
  const inWin = `datum.year >= ${x0} && datum.year <= ${x1}`;
  for (const l of spec.layer) {
    if (typeof l.mark === 'string') l.mark = {type: l.mark};
    if (['milestone_rules', 'released_model_line', 'plotted_models', 'model_label_leaders'].includes(l.name)) l.mark.clip = true;
    if (LABELS.includes(l.name)) l.transform = [{filter: inWin}, ...(l.transform || [])];
  }
  byName('model_labels').mark.fontSize = PRIMARY;
  byName('right_model_labels').mark.fontSize = PRIMARY;
  left = 122; top = 22; plotH = 344; H = top + plotH + 76;
  plotW = mode === 'early' ? W - left - 40 : W - left - 330;
}
spec.width = plotW; spec.height = plotH;
spec.padding = {left, top, right: W - left - plotW, bottom: H - top - plotH};
const vs = vl.compile(spec).spec;
const view = new vega.View(vega.parse(vs), {renderer: 'none'});
let svg = await view.toSVG();
fs.writeFileSync(out, svg);
console.log(mode, 'viewBox', svg.match(/viewBox="([^"]+)"/)[1]);
