const {test} = require("node:test");
const assert = require("node:assert/strict");
const {JSDOM} = require("jsdom");
const fs = require("node:fs");
const source = fs.readFileSync("custom_components/smartcamper_level_monitor/frontend/smartcamper-level-card.js","utf8");
function setup(active=true, valid=true) {
  const dom = new JSDOM("",{runScripts:"outside-only"});
  dom.window.eval(source);
  const card = dom.window.document.createElement("smartcamper-level-card");
  card.setConfig({pitch:"sensor.pitch",roll:"sensor.roll",session:"switch.session",zero:"button.zero"});
  const calls = [];
  card.hass = {states:{"sensor.pitch":{state:valid?"1.2":"unavailable"},"sensor.roll":{state:"0.5"},"switch.session":{state:active?"on":"off"},"button.zero":{state:"unknown"}},callService:(...args)=>calls.push(args)};
  return {dom,card,calls};
}
test("live measurement",()=>{const {card}=setup();assert.match(card.shadowRoot.textContent,/Live-Messung/);assert.match(card.shadowRoot.textContent,/1,20°/);});
test("missing measurement hides bubble and disables zero",()=>{const {card}=setup(true,false);assert.match(card.shadowRoot.textContent,/Keine Verbindung/);assert.equal(card.shadowRoot.querySelectorAll("circle").length,2);assert.equal(card.shadowRoot.querySelector("#zero").disabled,true);});
test("session control",()=>{const {card,calls}=setup(false);card.shadowRoot.querySelector("button").click();assert.deepEqual(JSON.parse(JSON.stringify(calls)),[["switch","turn_on",{entity_id:"switch.session"}]]);});
test("calibration requires confirmation",()=>{const {dom,card,calls}=setup();dom.window.confirm=()=>false;card.shadowRoot.querySelector("#zero").click();assert.equal(calls.length,0);dom.window.confirm=()=>true;card.shadowRoot.querySelector("#zero").click();assert.equal(calls[0][1],"press");});

function autoSetup(config={}, multiple=false) {
  const {dom,card,calls}=setup();
  const entities={}, states={};
  for (const device of multiple?["a","b"]:["a"]) {
    for (const [key,domain,value] of [["pitch","sensor","1.2"],["roll","sensor","0.5"],["session","switch","off"],["battery","sensor","90"],["zero","button","unknown"]]) {
      const id=domain+".renamed_"+device+"_"+key;
      entities[id]={entity_id:id,platform:"smartcamper_level_monitor",device_id:device,unique_id:device+"_"+key,translation_key:key};
      states[id]={state:value};
    }
  }
  card.setConfig(config);
  card.hass={entities,states,callService:(...args)=>calls.push(args)};
  return {card,calls};
}
test("automatic selection works with renamed entities",()=>{
  const {card,calls}=autoSetup();
  card.shadowRoot.querySelector("button").click();
  assert.equal(calls[0][2].entity_id,"switch.renamed_a_session");
});
test("multiple devices require explicit selection",()=>{
  const {card,calls}=autoSetup({},true);
  assert.match(card.shadowRoot.textContent,/Bitte Gerät auswählen/);
  assert.equal(card.shadowRoot.querySelector("button"),null);
  assert.equal(calls.length,0);
});
test("explicit device selection controls selected device",()=>{
  const {card,calls}=autoSetup({device_id:"b"},true);
  card.shadowRoot.querySelector("button").click();
  assert.equal(calls[0][2].entity_id,"switch.renamed_b_session");
});

test("visual editor selects device and clears obsolete entity overrides",()=>{
  const {dom}=setup();
  const editor=dom.window.document.createElement("smartcamper-level-card-editor");
  editor.setConfig({type:"custom:smartcamper-level-card",pitch:"sensor.old"});
  editor.hass={entities:{a:{platform:"smartcamper_level_monitor",device_id:"a"}},devices:{a:{name:"Wohnmobil"}}};
  let result;
  editor.addEventListener("config-changed",e=>result=e.detail.config);
  const select=editor.shadowRoot.querySelector("select");
  select.value="a";
  select.dispatchEvent(new dom.window.Event("change"));
  assert.equal(result.device_id,"a");
  assert.equal(result.pitch,undefined);
});

test("lift warning follows configured comparison height",()=>{
 const {card}=setup();
 card.setConfig({pitch:"sensor.pitch",roll:"sensor.roll",session:"switch.session",fl:"sensor.fl",max_lift_cm:10});
 const hass={states:{"sensor.pitch":{state:"1.2"},"sensor.roll":{state:"0.5"},"switch.session":{state:"on"},"sensor.fl":{state:"11.3"}},callService:()=>{}};
 card.hass=hass;
 assert.match(card.shadowRoot.querySelector('[role="alert"]').textContent,/10 cm/);
 assert.match(card.shadowRoot.textContent,/11,3 cm/);
 card.setConfig({...card.config,max_lift_cm:12});
 card.hass=hass;
 assert.equal(card.shadowRoot.querySelector('[role="alert"]'),null);
});
