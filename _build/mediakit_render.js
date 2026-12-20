const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const [htmlPath, out, shots] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage({viewport: {width: 794, height: 1123}});
  await pg.goto('file://' + htmlPath, {waitUntil: 'networkidle'});
  await pg.evaluate(() => document.fonts.ready);
  const over = await pg.evaluate(() => [...document.querySelectorAll('.page')]
    .map((p, i) => [i + 1, p.scrollHeight - p.clientHeight]).filter(x => x[1] > 1));
  const fonts = await pg.evaluate(() => [...document.fonts].filter(f => f.status == 'loaded').map(f => f.family + ' ' + f.weight).join(', '));
  console.log('overflow:', JSON.stringify(over));
  console.log('fonts:', fonts);
  await pg.pdf({path: out, format: 'A4', printBackground: true, preferCSSPageSize: true});
  if (shots) {
    const els = await pg.$$('.page');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({path: path.join(shots, `p${i + 1}.jpg`), type: 'jpeg', quality: 70});
  }
  await b.close();
})();
