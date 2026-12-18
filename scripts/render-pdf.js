// Render the built /curriculum-vitae/ page (from _data/curriculum-vitae.json) to assets/curriculum-vitae.pdf.
// Usage: node scripts/render-pdf.js _site/curriculum-vitae/index.html assets/curriculum-vitae.pdf
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [input = '_site/curriculum-vitae/index.html', output = 'assets/curriculum-vitae.pdf'] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'load' });
  await page.pdf({ path: output, format: 'A4', printBackground: false, preferCSSPageSize: true });
  await browser.close();
  console.log(`Wrote ${output}`);
})();
