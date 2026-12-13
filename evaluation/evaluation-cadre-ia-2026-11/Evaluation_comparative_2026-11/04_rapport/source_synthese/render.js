const { chromium } = require('playwright-core');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.dirname(process.argv[2]);
  const b64 = f => fs.readFileSync(path.join(dir, f)).toString('base64');
  const f5 = b64('pjs/files/plus-jakarta-sans-latin-500-normal.woff2');
  const f7 = b64('pjs/files/plus-jakarta-sans-latin-700-normal.woff2');
  const icoPath = path.join(dir, 'icon.png');
  const ico = fs.existsSync(icoPath) ? `<img src="data:image/png;base64,${b64('icon.png')}">` : '';
  const footer = `<style>
    @font-face{font-family:P5;src:url(data:font/woff2;base64,${f5}) format('woff2')}
    @font-face{font-family:P7;src:url(data:font/woff2;base64,${f7}) format('woff2')}
    .f{width:100%;margin:0 14mm;padding-top:3mm;border-top:1px solid #e2e8f0;display:flex;align-items:center;justify-content:space-between;
       font-family:P5;font-size:6.8pt;color:#64748b;letter-spacing:.02em;-webkit-print-color-adjust:exact;print-color-adjust:exact}
    .l{display:flex;align-items:center;gap:7px}.l img{width:15px;height:15px;border-radius:4px}
    .l b{font-family:P7;color:#0f172a;font-weight:700}
  </style><div class="f"><span class="l">${ico}<b>MgLytics</b>· Cadre méthodologique IA · mglytics.be/methodologie_ia · licence CC BY 4.0</span><span>Page <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
  const br = await chromium.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe' });
  const p = await br.newPage();
  await p.goto('file:///' + process.argv[2].replace(/\\/g, '/'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: footer,
    margin: { top: '10mm', bottom: '15mm' } });
  await br.close();
})();
