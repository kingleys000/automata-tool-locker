// Smoke test del portal real, sin activar cámara ni escribir en la base de datos.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {browserLaunchOptions} = require('./browser_env.cjs');
const {chromium} = require(process.argv[2] || 'playwright');
const baseUrl = process.argv[3] || 'http://127.0.0.1:8000';

async function comprobarAnimacion(page) {
  const inventario=page.locator('#graph-inventario');
  const operacion=page.locator('#graph-operacion');
  const siguiente=page.getByRole('button',{name:'Siguiente',exact:true});
  const anterior=page.getByRole('button',{name:'Anterior',exact:true});
  const alturaEnPantalla=nombre=>inventario.locator(`[data-state="${nombre}"] .node-label`)
    .evaluate(el=>el.transform.baseVal.getItem(0).matrix.f);
  const posicionPulso=()=>inventario.locator('.travelling').getAttribute('stroke-dashoffset').then(Number);
  await page.getByRole('button',{name:'Ver ejemplo'}).click();
  await page.clock.install();
  await page.clock.pauseAt(new Date(Date.now()+1000));
  const origenInicial=await alturaEnPantalla('Disponible');
  const destinoInicial=await alturaEnPantalla('Reservada');
  await siguiente.press('Enter');
  await page.clock.runFor(90);
  const origenEnDescenso=await alturaEnPantalla('Disponible');
  assert.ok(origenEnDescenso>origenInicial);
  assert.equal(await alturaEnPantalla('Reservada'),destinoInicial);
  await page.clock.runFor(160);
  assert.ok(await alturaEnPantalla('Disponible')>origenEnDescenso);
  const inicioPulso=await posicionPulso();
  await page.clock.runFor(165);
  assert.ok(await posicionPulso()<inicioPulso);
  assert.equal(await alturaEnPantalla('Reservada'),destinoInicial);
  assert.equal(await inventario.locator('.graph-node.active').count(),0);
  await page.clock.runFor(160);
  const destinoEnAscenso=await alturaEnPantalla('Reservada');
  assert.ok(destinoEnAscenso<destinoInicial);
  await page.clock.runFor(160);
  assert.ok(await alturaEnPantalla('Reservada')<destinoEnAscenso);
  assert.equal(await inventario.locator('.active').getAttribute('data-state'),'Reservada');
  assert.equal(await page.locator('.travelling').count(),0);
  assert.match(await page.locator('#transition-inventario').textContent(),/Solicitud verificada/);

  await siguiente.press('Enter');
  assert.equal(await inventario.locator('.animating').count(),0);
  assert.equal(await operacion.locator('.animating').count(),1);
  // Un retroceso interrumpe el recorrido y sigue la misma flecha en sentido inverso.
  await anterior.press('Enter');
  await page.clock.runFor(250);
  const pulsoInverso=operacion.locator('.travelling');
  const posicionInversa=Number(await pulsoInverso.getAttribute('stroke-dashoffset'));
  await page.clock.runFor(160);
  assert.ok(Number(await pulsoInverso.getAttribute('stroke-dashoffset'))>posicionInversa);
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.clock.runFor(32);
  assert.equal(await page.locator('.animating, .travelling').count(),0);
  assert.equal(await operacion.locator('.active').getAttribute('data-state'),'Abriendo');
  await siguiente.press('Enter');
  await page.clock.runFor(32);
  assert.equal(await page.locator('.animating, .travelling').count(),0);
  assert.equal(await operacion.locator('.active').getAttribute('data-state'),'Esperando retiro');
}

(async () => {
  const browser = await chromium.launch(browserLaunchOptions());
  const errors = [];
  fs.mkdirSync('artifacts', {recursive:true});
  for (const [name, route, viewport] of [
    ['control-desktop','control',{width:1440,height:1000}],
    ['monitor-tablet','monitor',{width:1280,height:800}],
    ['monitor-portrait','monitor',{width:800,height:1280}],
    ['control-mobile','control',{width:390,height:844}],
  ]) {
    const page = await browser.newPage({viewport});
    page.on('pageerror',error=>errors.push(error.message));
    await page.goto(baseUrl+'/'+route);
    await page.locator('#connection').filter({hasText:'Conectado'}).waitFor();
    assert.equal(await page.locator('.automaton-svg').count(),2);
    assert.equal(await page.locator('.graph-node.active').count(),2);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true, name+' horizontal overflow');
    if(route==='monitor'){
      assert.equal(await page.locator('nav, #history-body, [data-action]').count(),0);
      for(const [id,states,edges] of [['inventario',5,7],['operacion',8,16]]){
        const graph=page.locator('#graph-'+id);
        await graph.locator('.node-wall[d]').first().waitFor();
        assert.equal(await graph.locator('.node-wall[d]').count(),states);
        assert.equal(await graph.locator('.edge[marker-end]').count(),edges);
      }
      const cards=await page.locator('.automaton').all();
      const [first,second]=await Promise.all(cards.map(card=>card.boundingBox()));
      assert.ok(second.x+second.width<=viewport.width && second.y+second.height<=viewport.height);
      if(viewport.width>viewport.height) assert.ok(first.x+first.width<=second.x);
      else assert.ok(first.y+first.height<=second.y);
    }
    await page.screenshot({path:path.join('artifacts',name+'.png'),fullPage:true});
    if(name==='control-desktop'){
      const theme=page.getByRole('button',{name:'Modo oscuro'});
      assert.equal(await theme.getAttribute('aria-pressed'),'true');
      const stage=page.locator('.fair-stage');
      const originalBounds=await stage.boundingBox();
      await theme.click();
      assert.deepEqual(await stage.boundingBox(),originalBounds);
      await page.reload();
      await page.locator('html[data-tema="claro"]').waitFor();
      assert.equal(await theme.getAttribute('aria-pressed'),'false');
      await theme.click();
      assert.equal(await page.locator('html').getAttribute('data-tema'),'oscuro');
    }
    if(name==='monitor-tablet'){
      const graph=page.locator('#graph-inventario');
      const board=graph.locator('.board');
      const original=await board.getAttribute('d');
      await graph.press('ArrowRight');
      await page.waitForFunction(d=>document.querySelector('#graph-inventario .board').getAttribute('d')!==d,original);
      await graph.press('Home');
      await page.waitForFunction(d=>document.querySelector('#graph-inventario .board').getAttribute('d')===d,original);
      const edge=graph.locator('[data-edge]').first();
      await edge.focus();
      assert.equal(await page.locator('#transition-inventario').textContent(),await edge.getAttribute('aria-label'));
      await edge.press('Escape');
      await page.context().setOffline(true);
      await page.locator('#offline-banner').waitFor({state:'visible'});
      await page.context().setOffline(false);
      await page.locator('#connection').filter({hasText:'Conectado'}).waitFor();
      await page.locator('#offline-banner').waitFor({state:'hidden'});
      await comprobarAnimacion(page);
    }
    await page.close();
  }
  await browser.close();
  assert.deepEqual(errors,[]);
  console.log('Portal verificado en escritorio, tablet horizontal/vertical y móvil; reconexión correcta.');
})().catch(error=>{console.error(error);process.exit(1)});
