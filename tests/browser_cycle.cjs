// Un ciclo completo desde los botones reales y un segundo navegador de lectura.
// Usa observaciones controladas SOLO en tests/browser_fixture.py.
const assert = require('node:assert/strict');
const {spawn} = require('node:child_process');
const fs = require('node:fs');
const {pythonBin, browserLaunchOptions} = require('./browser_env.cjs');
const {chromium} = require(process.argv[2] || 'playwright');
(async()=>{
  const server = spawn(pythonBin(),['-u','tests/browser_fixture.py'],{windowsHide:true,stdio:['pipe','pipe','pipe']});
  let browser;
  try{
    await new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(new Error('Fixture no inicia')),15000);server.once('error',reject);server.stdout.on('data',chunk=>{if(chunk.toString().includes('UI_FIXTURE_READY')){clearTimeout(timer);resolve();}});server.stderr.on('data',chunk=>process.stderr.write(chunk));});
    browser=await chromium.launch(browserLaunchOptions());
    const control=await browser.newPage({viewport:{width:1440,height:1000}});
    const monitor=await browser.newPage({viewport:{width:1280,height:800}});
    const errors=[];control.on('pageerror',e=>errors.push(e.message));monitor.on('pageerror',e=>errors.push(e.message));
    await control.goto('http://127.0.0.1:8101/control');await monitor.goto('http://127.0.0.1:8101/monitor');
    const wait=async(page,id,value)=>page.waitForFunction(({id,value})=>document.getElementById(id)?.textContent===value,{id,value});
    const click=action=>control.locator(`[data-action="${action}"]`).click();
    await wait(control,'connection','Conectado');await wait(monitor,'connection','Conectado');
    const monitorWrites=[];
    monitor.on('request',request=>{if(request.method()==='POST') monitorWrites.push(request.url());});
    const next=monitor.getByRole('button',{name:'Siguiente',exact:true});
    await monitor.getByRole('button',{name:'Ver ejemplo'}).click();
    assert.ok(await monitor.getByRole('button',{name:'Anterior'}).isDisabled());
    await next.click();
    await wait(monitor,'inventory-state','Reservada');
    await wait(monitor,'operation-state','Abriendo');
    assert.equal(await monitor.locator('.edge-flow.travelling').count(),2);
    await monitor.getByRole('button',{name:'Anterior'}).click();
    await wait(monitor,'inventory-state','Disponible');
    const exampleStates=[
      ['Reservada','Abriendo'],['Reservada','Esperando retiro'],['Reservada','Cerrando'],
      ['Reservada','Verificando'],['Prestada','Completada'],['Prestada','Inactiva'],
      ['Prestada','Abriendo'],['Prestada','Esperando depósito'],['Prestada','Cerrando'],
      ['Prestada','Verificando'],['En revisión','Completada'],['En revisión','Inactiva'],
      ['Disponible','Inactiva'],
    ];
    for(const [inventory,operation] of exampleStates){
      await next.click();
      await wait(monitor,'inventory-state',inventory);
      await wait(monitor,'operation-state',operation);
    }
    await monitor.getByRole('button',{name:'Repetir'}).click();
    assert.ok(await monitor.getByRole('button',{name:'Anterior'}).isDisabled());
    const code=control.locator('#user-code'), selected=control.locator('[data-tool="destornillador"]');
    assert.ok(await control.locator('[data-action="solicitar"]').isDisabled());
    await code.fill('1002');
    await selected.click();
    await wait(control,'tool-title','Destornillador');
    await monitor.waitForResponse(async response=>response.url().includes('/api/estado') &&
      (await response.json()).tool.id==='destornillador');
    await wait(monitor,'monitor-tool','Martillo');
    await monitor.getByRole('button',{name:'Ver en vivo'}).click();
    await wait(monitor,'monitor-tool','Destornillador');
    await monitor.evaluate(()=>{
      const badge=document.getElementById('operation-state');
      window.observedStates=[badge.textContent];
      new MutationObserver(()=>window.observedStates.push(badge.textContent)).observe(badge,{childList:true});
    });
    server.stdin.write('destornillador\n');
    await wait(control,'recognition-state','Destornillador');
    const start=Date.now();await click('solicitar');await wait(monitor,'inventory-state','Reservada');const syncMs=Date.now()-start;
    assert.ok(syncMs<1000,`Actualización tablet: ${syncMs} ms`);
    await monitor.locator('#graph-inventario [aria-label="Disponible → Reservada · Solicitud verificada"] .travelling').waitFor();
    await wait(monitor,'operation-state','Esperando retiro');
    assert.equal(await control.locator('#fair-model').getAttribute('data-objeto'),'destornillador');
    server.stdin.write('vacio\n');
    await wait(monitor,'inventory-state','Prestada');await click('finalizar');
    await wait(monitor,'operation-state','Inactiva');
    assert.equal(await selected.locator('small').textContent(),'Prestada');
    assert.equal(await control.locator('[data-tool="martillo"] small').textContent(),'Disponible');
    assert.equal(await control.locator('#fair-model').getAttribute('data-objeto'),'');
    await code.fill('1001');
    assert.ok(await control.locator('[data-action="devolver"]').isDisabled());
    await code.fill('1002');await click('devolver');
    await wait(monitor,'operation-state','Esperando depósito');
    server.stdin.write('destornillador\n');
    await wait(monitor,'inventory-state','En revisión');await click('finalizar');
    await wait(monitor,'operation-state','Inactiva');await code.fill('ADMIN');await control.getByText('Revisión del encargado',{exact:true}).click();await click('aprobar');await wait(monitor,'inventory-state','Disponible');
    const data=await (await monitor.request.get('http://127.0.0.1:8101/api/estado')).json();
    assert.equal(data.loan_count,1);assert.equal(data.active_loan,null);assert.ok(data.loans[0].returned_at);
    await monitor.locator('#graph-inventario [data-state="Disponible"].active').waitFor();
    assert.equal(await monitor.locator('#graph-inventario .edge.latest').count(),1);assert.deepEqual(errors,[]);
    assert.deepEqual(await monitor.evaluate(()=>window.observedStates),[
      'Inactiva','Abriendo','Esperando retiro','Cerrando','Verificando','Completada','Inactiva',
      'Abriendo','Esperando depósito','Cerrando','Verificando','Completada','Inactiva',
    ]);
    assert.deepEqual(monitorWrites,[]);
    fs.writeFileSync('artifacts/browser-cycle.json',JSON.stringify({result:'passed',source:'observaciones controladas solo en tests',tablet_update_ms:syncMs,loans:data.loan_count,events:data.revision},null,2));
    console.log(`Ciclo completo de UI correcto; monitor actualizado en ${syncMs} ms. Observaciones controladas de prueba.`);
  }finally{
    if(browser)await browser.close();server.kill();
  }
})().catch(error=>{console.error(error);process.exitCode=1});
