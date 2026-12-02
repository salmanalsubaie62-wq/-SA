// Render the report HTML to PDF with the pre-installed Chromium.
// Usage: node render_pdf.js <input.html> <output.pdf>
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [input, output] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  // Header and footer carry only text; build_interim_pdf.py paints the dark background under every page.
  const band = (content) => `
    <style>#header, #footer { padding: 0 !important; margin: 0 !important; }</style>
    <div style="box-sizing:border-box; width:100%; height:100%; display:flex; align-items:center;
                justify-content:space-between; padding:0 17mm;
                font-family:Inter, sans-serif; font-size:7px; letter-spacing:0.12em; color:#7d838e;">
      ${content}
    </div>`;

  await page.pdf({
    path: output,
    printBackground: true,
    displayHeaderFooter: true,
    preferCSSPageSize: true,
    headerTemplate: band(
      '<span>GLOBAL RESEARCH REPORT 2026 · INTERIM (PHASES 1–2)</span><span>RESEARCH CUTOFF 2 DEC 2026</span>'),
    footerTemplate: band(
      '<span>AI SOFTWARE DEVELOPMENT PLATFORM INVESTIGATION</span>' +
      '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span>'),
  });
  await browser.close();
})();
