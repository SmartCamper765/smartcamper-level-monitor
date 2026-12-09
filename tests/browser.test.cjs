const {test}=require("node:test");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
test("dashboard in Chromium at tablet and phone widths",async()=>{
 const browser=await chromium.launch({headless:true});
 try {
  const page=await browser.newPage({viewport:{width:1024,height:768}});
  await page.setContent("<html><body></body></html>");
  await page.addScriptTag({path:"custom_components/smartcamper_level_monitor/frontend/smartcamper-level-card.js"});
  await page.evaluate(()=>{
   window.calls=[];
   const card=document.createElement("smartcamper-level-card");
   card.setConfig({pitch:"sensor.pitch",roll:"sensor.roll",session:"switch.session",zero:"button.zero"});
   card.hass={states:{"sensor.pitch":{state:"1.2"},"sensor.roll":{state:"0.5"},"switch.session":{state:"on"},"button.zero":{state:"unknown"}},callService:(...args)=>window.calls.push(args)};
   document.body.append(card);
  });
  const card=page.locator("smartcamper-level-card");
  assert.match(await card.evaluate(el=>el.shadowRoot.textContent),/Live-Messung/);
  assert.match(await card.evaluate(el=>el.shadowRoot.textContent),/1.20°/);
  page.once("dialog",d=>d.accept());
  await card.locator("#zero").click();
  assert.equal(await page.evaluate(()=>window.calls[0][1]),"press");
  await page.setViewportSize({width:390,height:844});
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  await page.evaluate(()=>{const c=document.querySelector("smartcamper-level-card");c.hass={states:{"sensor.pitch":{state:"unavailable"},"sensor.roll":{state:"0.5"},"switch.session":{state:"on"}},callService:()=>{}}});
  assert.match(await card.evaluate(el=>el.shadowRoot.textContent),/Keine Verbindung/);
  assert.equal(await card.locator("#zero").isDisabled(),true);
 } finally {await browser.close();}
});
