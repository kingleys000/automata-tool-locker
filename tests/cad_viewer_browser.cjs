// Regresión visual: cargar el modelo sin errores no basta; debe verse iluminado.
// Requiere el visor iniciado con hardware/caja_v1/abrir_visor.py.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {chromium} = require('playwright');
const {browserLaunchOptions} = require('./browser_env.cjs');
const baseUrl = process.argv[2] || 'http://127.0.0.1:8002/visor/';

async function renderedColors(page) {
  return page.evaluate(() => new Promise(resolve => {
    // La animación del visor dibuja antes de este callback, en el mismo frame.
    requestAnimationFrame(() => {
      const canvas = document.querySelector('#scene canvas');
      const gl = canvas.getContext('webgl2');
      const pixels = new Uint8Array(canvas.width * canvas.height * 4);
      gl.readPixels(0, 0, canvas.width, canvas.height, gl.RGBA, gl.UNSIGNED_BYTE, pixels);
      let colored = 0, black = 0, opaque = 0;
      for (let i = 0; i < pixels.length; i += 4) {
        const [r, g, b, a] = pixels.subarray(i, i + 4);
        if (a > 250) opaque++;
        if (a > 250 && Math.max(r, g, b) - Math.min(r, g, b) > 45 && Math.max(r, g, b) > 70) colored++;
        if (a > 250 && Math.max(r, g, b) < 15) black++;
      }
      const total = canvas.width * canvas.height;
      resolve({colored: colored / total, black: black / total, opaque: opaque / total});
    });
  }));
}

(async () => {
  const browser = await chromium.launch(browserLaunchOptions());
  try {
    const page = await browser.newPage({viewport: {width: 1440, height: 1000}});
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(baseUrl);
    await page.waitForSelector('body[data-ready="true"][data-part="assembly"]');
    const assembled = await renderedColors(page);
    assert.ok(assembled.opaque > .95, 'Se leyó un frame completo del canvas');
    assert.ok(assembled.colored > .015, `El montaje debe mostrar piezas de color: ${JSON.stringify(assembled)}`);
    assert.ok(assembled.black < .01, `El montaje no debe ser una silueta negra: ${JSON.stringify(assembled)}`);
    fs.mkdirSync('artifacts', {recursive: true});
    await page.screenshot({path: 'artifacts/cad-visor-corrected.png'});
    await page.selectOption('#part', '08_martillo');
    await page.waitForSelector('body[data-ready="true"][data-part="08_martillo"]');
    const single = await renderedColors(page);
    assert.ok(single.colored > .015, 'La herramienta STL conserva su color');
    await page.selectOption('#part', 'assembly');
    await page.waitForSelector('body[data-ready="true"][data-part="assembly"]');
    await page.locator('#door').fill('0');
    await page.locator('#explode').fill('100');
    await page.locator('#reset').click();
    const exploded = await renderedColors(page);
    assert.ok(exploded.colored > .015 && exploded.black < .01, 'El despiece conserva iluminación y colores');
    assert.deepEqual(errors, []);
    console.log(JSON.stringify({result: 'passed', assembled, single, exploded}));
  } finally {
    await browser.close();
  }
})().catch(error => {console.error(error); process.exitCode = 1;});
