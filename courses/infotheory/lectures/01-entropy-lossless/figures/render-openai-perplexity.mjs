import fs from 'fs'; import * as vega from 'vega'; import * as vl from 'vega-lite';
const [,, inp, out] = process.argv;
let txt = fs.readFileSync(inp, 'utf8');
// The page's "blue" theme names colours theme1..theme5; these hex values are our approximation.
const theme = {theme1:'#0b2f6b', theme2:'#1d4ed8', theme4:'#64748b', theme5:'#93c5fd', theme3:'#3b82f6'};
for (const [k,v] of Object.entries(theme)) txt = txt.replaceAll(`"${k}"`, `"${v}"`);
const spec = JSON.parse(txt);
spec.width = 640; spec.height = 400;
spec.padding = {left: 10, top: 10, bottom: 10, right: 190};
spec.config = {font: 'Noto Sans, Arial, sans-serif', view: {stroke: null},
  title: {fontSize: 18, subtitleFontSize: 14, anchor: 'start'},
  axis: {labelFontSize: 13, titleFontSize: 14}, text: {fontSize: 12}};
const vs = vl.compile(spec).spec;
const view = new vega.View(vega.parse(vs), {renderer: 'none'});
fs.writeFileSync(out, await view.toSVG());
