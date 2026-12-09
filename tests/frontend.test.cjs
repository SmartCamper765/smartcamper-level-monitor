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
test("live measurement",()=>{const {card}=setup();assert.match(card.shadowRoot.textContent,/Live-Messung/);assert.match(card.shadowRoot.textContent,/1.20°/);});
test("missing measurement hides bubble and disables zero",()=>{const {card}=setup(true,false);assert.match(card.shadowRoot.textContent,/Keine Verbindung/);assert.equal(card.shadowRoot.querySelectorAll("circle").length,2);assert.equal(card.shadowRoot.querySelector("#zero").disabled,true);});
test("session control",()=>{const {card,calls}=setup(false);card.shadowRoot.querySelector("button").click();assert.deepEqual(JSON.parse(JSON.stringify(calls)),[["switch","turn_on",{entity_id:"switch.session"}]]);});
test("calibration requires confirmation",()=>{const {dom,card,calls}=setup();dom.window.confirm=()=>false;card.shadowRoot.querySelector("#zero").click();assert.equal(calls.length,0);dom.window.confirm=()=>true;card.shadowRoot.querySelector("#zero").click();assert.equal(calls[0][1],"press");});
