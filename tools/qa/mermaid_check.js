// Render Mermaid diagrams in local Chrome. Usage: node mermaid_check.js < [{id, code}] -> JSON on stdout
const fs = require('fs'), puppeteer = require('puppeteer-core');
(async () => {
  const input = JSON.parse(fs.readFileSync(0, 'utf8'));
  const browser = await puppeteer.launch({executablePath: process.env.CHROME || '/usr/bin/google-chrome',
    args: ['--no-sandbox', '--headless=new']});
  const page = await browser.newPage();
  await page.setContent('<html><body><div id="c"></div></body></html>');
  await page.addScriptTag({path: require.resolve('mermaid/dist/mermaid.min.js')});
  await page.evaluate(() => mermaid.initialize({startOnLoad: false, securityLevel: 'strict'}));
  const results = [];
  for (const [i, d] of input.entries()) {
    results.push(await page.evaluate(async (id, code, n) => {
      try {
        const {svg} = await mermaid.render('m' + n, code);
        const holder = document.createElement('div'); holder.innerHTML = svg; document.body.appendChild(holder);
        const box = holder.querySelector('svg').getBBox(); holder.remove();
        return {id, ok: box.width > 0 && box.height > 0, width: box.width, height: box.height, error: null};
      } catch (e) { return {id, ok: false, error: String(e.message || e).slice(0, 300)}; }
    }, d.id, d.code, i));
  }
  const version = await page.evaluate(() => mermaid.version || null);
  await browser.close();
  process.stdout.write(JSON.stringify({engine: 'mermaid ' + (version || require('mermaid/package.json').version) +
    ' in ' + (await (async () => require('child_process').execSync((process.env.CHROME || '/usr/bin/google-chrome') + ' --version').toString().trim())()),
    results}, null, 1));
})().catch(e => { console.error(e); process.exit(2); });
