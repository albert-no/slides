// lecture01 S31 variant of render-openai-perplexity.mjs: same spec, same colour approximation,
// larger plot and type so every label renders at >= 20 px on a 1280x720 slide at 1:1 scale.
// Usage: node l1-render-openai-perplexity.mjs openai-perplexity-spec.json l1-openai-perplexity.svg
import fs from 'fs'; import * as vega from 'vega'; import * as vl from 'vega-lite';
const [,, inp, out] = process.argv;
let txt = fs.readFileSync(inp, 'utf8');
// The page's "blue" theme names colours theme1..theme5; these hex values are our approximation.
const theme = {theme1:'#0b2f6b', theme2:'#1d4ed8', theme4:'#64748b', theme5:'#93c5fd', theme3:'#3b82f6'};
for (const [k,v] of Object.entries(theme)) txt = txt.replaceAll(`"${k}"`, `"${v}"`);
const spec = JSON.parse(txt);
spec.width = 800; spec.height = 320;
spec.padding = {left: 6, top: 6, bottom: 6, right: 0};
// Layout only: widen the left gutter that holds the milestone labels so 20 px text fits.
spec.params = spec.params.map(p => p.name === 'milestoneGutter' ? {...p, value: 300} : p);
spec.config = {font: 'Noto Sans, Arial, sans-serif', view: {stroke: null},
  title: {fontSize: 24, subtitleFontSize: 20, anchor: 'start'},
  axis: {labelFontSize: 20, titleFontSize: 21}, text: {fontSize: 20}};
const vs = vl.compile(spec).spec;
const view = new vega.View(vega.parse(vs), {renderer: 'none'});
// CROP: autosize leaves blank space right of the callout labels; trim the canvas to the
// drawn content (measured from a render) without moving or scaling any mark.
let svg = await view.toSVG();
const CROP_W = Number(process.env.CROP_W || 0);
if (CROP_W) svg = svg.replace(/width="(\d+)" height="(\d+)" viewBox="0 0 \d+ (\d+)"><rect width="\d+"/,
  (m, w, h, vh) => `width="${CROP_W}" height="${h}" viewBox="0 0 ${CROP_W} ${vh}"><rect width="${CROP_W}"`);
fs.writeFileSync(out, svg);
