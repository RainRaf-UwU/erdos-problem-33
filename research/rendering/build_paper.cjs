const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const depRoot = process.env.PAPER_NODE_MODULES || path.join(__dirname, 'node_modules');
const { marked } = require(path.join(depRoot, 'marked'));
const { chromium } = require(path.join(depRoot, 'playwright'));
const root = path.resolve(__dirname, '..');
const output = root;
const katexDir = path.join(__dirname, 'package', 'dist');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const source = fs.readFileSync(path.join(output, 'erdos33_paper.md'), 'utf8');
const maths = [];
let body = source.replace(/\\\[([\s\S]*?)\\\]/g, (_, tex) => {
  const n = maths.length;
  maths.push(`<div class="math-block" data-latex="${esc(tex.trim())}"></div>`);
  return `\n\n<div class="math-placeholder" data-index="${n}"></div>\n\n`;
});
body = body.replace(/\$([^\n$]+?)\$/g, (_, tex) => {
  const n = maths.length;
  maths.push(`<span class="math-inline" data-latex="${esc(tex)}"></span>`);
  return `<span class="math-placeholder" data-index="${n}"></span>`;
});
body = marked.parse(body, { gfm: true });
body = body.replace(/<(div|span) class="math-placeholder" data-index="(\d+)"><\/\1>/g,
  (_, tag, n) => maths[Number(n)]);
let section = 0;
const headings = [];
body = body.replace(/<h2>([\s\S]*?)<\/h2>/g, (_, title) => {
  section++;
  const id = `section-${section}`;
  headings.push(`<li><a href="#${id}">${title}</a></li>`);
  return `<h2 id="${id}">${title}</h2>`;
});
body = body.replace('<div class="toc"></div>', `<nav class="toc"><div class="toc-title">目录</div><ol>${headings.join('')}</ol></nav>`);
body = body.replace(/<p>\[(\d+)\]/g, (_, n) => `<p class="reference" id="ref-${n}">[${n}]`);
let katexCss = fs.readFileSync(path.join(katexDir, 'katex.min.css'), 'utf8');
katexCss = katexCss.replace(/url\(([^)]+)\)/g, (_, value) => {
  const clean = value.replace(/^['"]|['"]$/g, '');
  const file = path.join(katexDir, clean);
  const ext = path.extname(file).slice(1);
  const mime = ext === 'woff2' ? 'font/woff2' : ext === 'woff' ? 'font/woff' : 'font/ttf';
  return `url(data:${mime};base64,${fs.readFileSync(file).toString('base64')})`;
});
const katexJs = fs.readFileSync(path.join(katexDir, 'katex.min.js'), 'utf8');
const html = `<!doctype html><html lang="zh-CN"><head><meta charset="UTF-8">
<title>幂加法补集的稀疏扰动、碰撞集中与平方模稳定性</title>
<style>${katexCss}
@page { size: A4; margin: 22mm 22mm 21mm; }
* { box-sizing: border-box; }
html { color: #151515; background: white; }
body { margin: 0 auto; max-width: 166mm; font-family: 'Times New Roman', 'SimSun', 'Noto Sans SC', serif; font-size: 10.6pt; line-height: 1.63; }
h1 { font-family: 'SimSun', 'Noto Sans SC', serif; font-weight: bold; font-size: 21pt; line-height: 1.36; text-align: center; margin: 5mm 0 3mm; }
.subtitle { text-align: center; font-size: 11pt; line-height: 1.4; margin: 0 6mm; }
.byline { text-align: center; color: #555; font-size: 9pt; margin: 4mm 0 7mm; }
p { margin: 2.5mm 0; orphans: 3; widows: 3; text-align: justify; overflow-wrap: break-word; }
p:has(+ .math-block) { break-after: avoid; page-break-after: avoid; }
h2 { margin: 7mm 0 3mm; font-size: 14pt; line-height: 1.3; font-weight: bold; break-after: avoid; page-break-after: avoid; }
h3 { margin: 5mm 0 2mm; font-size: 11.5pt; line-height: 1.35; break-after: avoid; page-break-after: avoid; }
strong { font-weight: bold; }
em { font-style: normal; }
a { color: #151515; text-decoration: none; }
li { margin: 1mm 0; }
.math-block { font-size: 10.6pt; margin: 3mm 0; break-inside: avoid; page-break-inside: avoid; line-height: 1.2; }
.katex-display { margin: 0; }
.katex { font-size: 1.10em; }
.math-inline { white-space: nowrap; }
.toc { margin: 7mm 0 6mm; border-top: .5pt solid #999; border-bottom: .5pt solid #999; padding: 3mm 0; }
.toc-title { font-weight: bold; text-align: center; margin-bottom: 1mm; }
.toc ol { columns: 2; padding-left: 0; margin: 0; list-style: none; font-size: 9pt; line-height: 1.55; }
.toc li { break-inside: avoid; margin: 0; }
table { border-collapse: collapse; width: 100%; margin: 4mm 0; font-size: 9pt; line-height: 1.4; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { font-weight: bold; border-top: 1pt solid #333; border-bottom: .6pt solid #333; padding: 2mm 1.5mm; text-align: left; }
td { border-bottom: .3pt solid #ccc; padding: 1.6mm 1.5mm; vertical-align: top; }
tbody tr:last-child td { border-bottom: 1pt solid #333; }
.reference { font-size: 9.2pt; line-height: 1.5; text-align: left; break-inside: avoid; }
@media screen { body { padding: 18mm 0; } }
</style></head><body>${body}
<script>${katexJs}</script>
<script>
window.mathErrors=[];
for (const el of document.querySelectorAll('[data-latex]')) {
 try { katex.render(el.dataset.latex, el, {displayMode:el.classList.contains('math-block'), throwOnError:true, output:'html', strict:'ignore', trust:false}); }
 catch(e) { window.mathErrors.push({tex:el.dataset.latex,error:e.message}); el.textContent='FORMULA ERROR: '+el.dataset.latex; }
}
window.paperRendered=true;
</script></body></html>`;
fs.writeFileSync(path.join(output, 'erdos33_paper.html'), html, 'utf8');

(async () => {
 const browser = await chromium.launch({executablePath:process.env.PAPER_BROWSER || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless:true});
 const page = await browser.newPage({viewport:{width:900,height:1200}});
 await page.goto(pathToFileURL(path.join(output,'erdos33_paper.html')).href, {waitUntil:'load'});
 await page.waitForFunction(() => window.paperRendered === true);
 await page.evaluate(() => document.fonts.ready);
 await page.emulateMedia({media:'print'});
 const adjusted = await page.evaluate(() => {
   const changes=[];
   for(const el of document.querySelectorAll('.math-block')) {
     const math=el.querySelector('.katex-display > .katex > .katex-html');
     if(!math) continue;
     const width=el.clientWidth;
     const bases=[...math.children].filter(child=>child.classList.contains('base'));
     const expressionWidth=bases.reduce((sum,child)=>sum+child.getBoundingClientRect().width,0);
     const tag=math.querySelector(':scope > .tag');
     const actual=expressionWidth+(tag ? 2*tag.getBoundingClientRect().width+20 : 0);
     if(actual>width) {
       const base=parseFloat(getComputedStyle(el).fontSize);
       const next=base*width/actual*.99;
       el.style.fontSize=next+'px';
       changes.push({tex:el.dataset.latex,fontPt:next*.75,width,actual});
     }
   }
   return changes;
 });
 const errors = await page.evaluate(() => window.mathErrors);
 if(errors.length) throw Error(JSON.stringify(errors,null,2));
 const report={inlineMath:await page.locator('.math-inline').count(),displayMath:await page.locator('.math-block').count(),sections:headings.length,mathErrors:errors,adjusted};
 fs.writeFileSync(path.join(__dirname,'render_checks.json'),JSON.stringify(report,null,2));
 // Save the resized, fully rendered, self-contained HTML as an editable companion.
 fs.writeFileSync(path.join(output,'erdos33_paper.html'),await page.content(),'utf8');
 await page.pdf({path:path.join(output,'erdos33_paper.pdf'),format:'A4',printBackground:true,
   margin:{top:'22mm',right:'22mm',bottom:'21mm',left:'22mm'},
   displayHeaderFooter:true,
   headerTemplate:'<div style="width:100%;font-size:8px;color:#777;padding:0 22mm;font-family:serif;text-align:right;">幂加法补集：稀疏扰动与平方模稳定性</div>',
   footerTemplate:'<div style="width:100%;font-size:9px;color:#666;text-align:center;font-family:serif;"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'});
 console.log(JSON.stringify({inlineMath:report.inlineMath,displayMath:report.displayMath,sections:report.sections,mathErrors:errors.length,adjustedCount:adjusted.length,smallestAdjustedFont:adjusted.length ? Math.min(...adjusted.map(x=>x.fontPt)):null,adjusted},null,2));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
