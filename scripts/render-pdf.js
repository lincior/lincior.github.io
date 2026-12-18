// Render the built /resume/ page (from _data/curriculum-vitae.json) to assets/resume.pdf.
// Usage: node scripts/render-pdf.js _site/resume/index.html assets/resume.pdf
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [input = '_site/resume/index.html', output = 'assets/resume.pdf'] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'load' });
  await page.pdf({ path: output, format: 'A4', printBackground: false, preferCSSPageSize: true });
  await browser.close();
  console.log(`Wrote ${output}`);
})();
