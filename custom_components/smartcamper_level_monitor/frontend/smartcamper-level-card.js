class SmartCamperLevelCard extends HTMLElement {
  setConfig(config) {
    if (!config) throw new Error("Configuration required");
    this.config = config;
    if (!this.shadowRoot) this.attachShadow({mode:"open"});
  }
  set hass(hass) {
    this._hass = hass;
    if (!this.config) return;
    const registry = Object.values(hass.entities || {});
    const candidates = registry.filter(e => e.platform === "smartcamper_level_monitor" && e.device_id);
    const devices = [...new Set(candidates.map(e => e.device_id))];
    const explicit = candidates.find(e => e.entity_id === this.config.session || e.entity_id === this.config.pitch);
    const device = this.config.device_id || explicit?.device_id || (devices.length === 1 ? devices[0] : null);
    const c = {...this.config};
    const keys = {pitch:"pitch",roll:"roll",battery:"battery",session:"session",zero:"zero",fl:"FL",fr:"FR",rl:"RL",rr:"RR"};
    for (const [key,suffix] of Object.entries(keys)) {
      if (c[key] && hass.states[c[key]]) continue;
      const match = candidates.find(e => e.device_id === device && (e.unique_id?.endsWith("_"+suffix) || e.translation_key === suffix.toLowerCase()));
      if (match) c[key] = match.entity_id;
    }
    if (!c.pitch || !c.roll || !c.session || !hass.states[c.session]) {
      this.shadowRoot.innerHTML = '<ha-card style="padding:16px">SmartCamper Level Monitor: '+(devices.length > 1 ? 'Bitte Gerät auswählen (device_id).' : 'Keine passenden Entitäten gefunden. Integration und Entitäten prüfen.')+'</ha-card>';
      return;
    }
    const state = id => hass.states[id]?.state;
    const number = id => { const s = state(id); return s == null || s === "" ? NaN : Number(s); };
    const pitch = number(c.pitch), roll = number(c.roll), battery = number(c.battery);
    const active = state(c.session) === "on";
    const attrs = hass.states[c.session]?.attributes || {};
    const rssi = typeof attrs.advertisement_rssi === "number" && Number.isFinite(attrs.advertisement_rssi) ? attrs.advertisement_rssi : null;
    const oldRssi = Number.isFinite(attrs.last_advertisement_rssi) ? attrs.last_advertisement_rssi : null;
    const age = Number.isFinite(attrs.advertisement_age_seconds) ? Math.max(0,Math.round(attrs.advertisement_age_seconds)) : null;
    const seen = Date.parse(attrs.advertisement_last_seen);
    const signalText = Number.isFinite(seen) && oldRssi !== null ? oldRssi+" dBm (Stand "+new Date(seen).toLocaleTimeString("de-DE")+")" : oldRssi !== null && age !== null ? oldRssi+" dBm (Alter bei Abfrage: "+age+" s)" : rssi !== null ? rssi+" dBm" : "—";
    const end = Date.parse(attrs.session_end);
    const last = Date.parse(attrs.last_measurement);
    const remaining = () => {
      if (!active || !Number.isFinite(end)) return "—";
      const seconds = Math.max(0, Math.ceil((end-Date.now())/1000));
      return String(Math.floor(seconds/60)).padStart(2,"0")+":"+String(seconds%60).padStart(2,"0");
    };
    const valid = active && Number.isFinite(pitch) && Number.isFinite(roll);
    const fmt = (n, digits=1) => Number.isFinite(n) ? n.toLocaleString("de-DE",{minimumFractionDigits:digits,maximumFractionDigits:digits}) : "—";
    const limit = typeof c.max_lift_cm === "number" && Number.isFinite(c.max_lift_cm) && c.max_lift_cm > 0 ? c.max_lift_cm : 10;
    const excessive = valid && ["fl","fr","rl","rr"].some(key => number(c[key]) > limit);
    const lift = key => valid ? fmt(number(c[key])) : "—";
    const wheelColor = key => { const n = number(c[key]); return !valid || !Number.isFinite(n) || n < 0 ? "#777" : n <= 0.1 ? "#55c78a" : n > limit ? "#ef7777" : "#e5b35d"; };
    const tilt = Math.max(Math.abs(pitch),Math.abs(roll));
    const bubbleColor = tilt <= 0.3 ? "#55c78a" : tilt <= 1 ? "#e5b35d" : "#ef7777";
    const x = valid ? Math.max(-35,Math.min(35,-roll*8)) : 0;
    const y = valid ? Math.max(-35,Math.min(35,pitch*8)) : 0;
    this.shadowRoot.innerHTML = `
      <style>
      ha-card{background:#17191d;color:#eee;padding:16px;border:1px solid #55442b;border-radius:16px;font-family:inherit}
      h2{font-size:18px;margin:0;color:#e5b35d} .status{font-size:13px;color:#ccc;margin:8px 0}
      svg{width:100%;max-height:280px;display:block} .values{display:flex;justify-content:space-around;gap:8px;text-align:center}
      strong{color:#e5b35d;font-size:20px} button{width:100%;padding:12px;margin-top:10px;background:#d99b42;color:#17191d;border:0;border-radius:10px;font-weight:bold;cursor:pointer}
      button:disabled{opacity:.5;cursor:default} small{display:block;color:#bbb;margin-top:8px}
      </style>
      <ha-card><h2>SmartCamper Level Monitor</h2>
      <div class="status">${valid?"Live-Messung":active?"Keine Verbindung / warte auf Messwerte":"Messbetrieb ausgeschaltet"}</div>
      <div class="status">Restzeit: <span id="remaining">${remaining()}</span> · Letzte Messung: ${Number.isFinite(last)?new Date(last).toLocaleTimeString("de-DE"):"—"}</div>
      <div class="status">Bluetooth-Signal: ${signalText}</div>
       ${excessive ? '<div role="alert" style="color:#ef7777;margin:12px 0;font-weight:bold">Berechnete Anhebung überschreitet den Vergleichswert von '+limit+' cm. Anderen Stellplatz prüfen. Keine Freigabe zum Auffahren.</div>' : ""}
      <svg viewBox="0 0 320 300" role="img" aria-label="Wohnmobil Draufsicht">
      <rect x="108" y="12" width="104" height="276" rx="20" fill="#30343b" stroke="#ad8a50"/>
      <path d="M120 54 L130 26 H190 L200 54 Z" fill="#587180"/>
      ${[["fl",98,60],["fr",205,60],["rl",98,220],["rr",205,220]].map(([key,a,b])=>`<rect x="${a}" y="${b}" width="17" height="34" rx="4" fill="${wheelColor(key)}"/>`).join("")}
      <circle cx="160" cy="150" r="42" fill="none" stroke="#888"/><circle cx="160" cy="150" r="15" fill="none" stroke="#888"/>
      <path d="M118 150 H202 M160 108 V192" stroke="#888"/>
      ${valid?`<circle cx="${160+x}" cy="${150+y}" r="8" fill="${bubbleColor}"/>`:""}
      ${[["fl",48,75,"VL"],["fr",272,75,"VR"],["rl",48,235,"HL"],["rr",272,235,"HR"]].map(([key,a,b,label])=>`<text x="${a}" y="${b-15}" text-anchor="middle" fill="#ccc" font-size="12">${label}</text><text x="${a}" y="${b+7}" text-anchor="middle" fill="${wheelColor(key)}" font-size="18">${lift(key)} cm</text>`).join("")}
      </svg><div class="values"><div>Längs<br><strong>${valid?fmt(pitch,2)+"°":"—"}</strong></div><div>Quer<br><strong>${valid?fmt(roll,2)+"°":"—"}</strong></div><div>Batterie<br><strong>${valid?fmt(battery,0)+" %":"—"}</strong></div></div>
      <button ${["on","off"].includes(state(c.session))?"":"disabled"}>${active?"Messung beenden":"Messung starten"}</button>
       ${c.zero ? `<button id="zero" ${valid && state(c.zero) !== "unavailable" && state(c.zero) != null ? "" : "disabled"}>Nullstellung kalibrieren</button>` : ""}<small>Farben dienen nur der Neigungsorientierung. Anhebehöhen sind Schätzwerte. Nur nach bestätigter Sensorausrichtung verwenden.</small></ha-card>`;
    clearInterval(this._countdown);
    if (active && Number.isFinite(end) && this.isConnected) this._countdown = setInterval(()=>{
      const node=this.shadowRoot.querySelector("#remaining");
      if(node) node.textContent=remaining();
      if(Date.now()>=end) clearInterval(this._countdown);
    },1000);
    this.shadowRoot.querySelector("button").onclick = () => hass.callService("switch",active?"turn_off":"turn_on",{entity_id:c.session});
    const zero = this.shadowRoot.querySelector("#zero");
    if (zero) zero.onclick = () => {
      if (window.confirm("Steht das Wohnmobil tatsächlich waagerecht? Aktuelle Neigung als Nullpunkt speichern?"))
        hass.callService("button","press",{entity_id:c.zero});
    };
  }
  disconnectedCallback(){clearInterval(this._countdown);}
  static getConfigElement(){return document.createElement("smartcamper-level-card-editor");}
  static getStubConfig(){return {type:"custom:smartcamper-level-card"};}
  getCardSize(){return 6;}
}
if (!customElements.get("smartcamper-level-card")) customElements.define("smartcamper-level-card",SmartCamperLevelCard);

window.customCards = window.customCards || [];
if (!window.customCards.some(c => c.type === "smartcamper-level-card")) window.customCards.push({type:"smartcamper-level-card",name:"SmartCamper Level Monitor",description:"Bluetooth-Wasserwaage für Wohnmobile"});

class SmartCamperLevelCardEditor extends HTMLElement {
  setConfig(config) { this._config = {...config}; this.render(); }
  set hass(hass) { this._hass = hass; this.render(); }
  render() {
    if (!this._config || !this._hass) return;
    if (!this.shadowRoot) this.attachShadow({mode:"open"});
    const devices = [...new Set(Object.values(this._hass.entities || {}).filter(e=>e.platform==="smartcamper_level_monitor" && e.device_id).map(e=>e.device_id))];
    const label = document.createElement("label");
    label.textContent = "SmartCamper-Gerät";
    const select = document.createElement("select");
    select.style.cssText="display:block;width:100%;padding:12px;margin:8px 0;background:var(--card-background-color);color:var(--primary-text-color)";
    select.add(new Option("Automatisch erkennen",""));
    for (const id of devices) {
      const device = this._hass.devices?.[id];
      select.add(new Option(device?.name_by_user || device?.name || id,id));
    }
    select.value=this._config.device_id || "";
    select.onchange=()=>{
      const config={...this._config};
      for (const key of ["pitch","roll","battery","session","zero","fl","fr","rl","rr"]) delete config[key];
      if(select.value) config.device_id=select.value; else delete config.device_id;
      this._config=config;
      this.dispatchEvent(new CustomEvent("config-changed",{detail:{config},bubbles:true,composed:true}));
    };
    const hint=document.createElement("p");
    hint.textContent="Die zugehörigen Entitäten werden automatisch erkannt.";
    const heightLabel=document.createElement("label");
    heightLabel.textContent="Vergleichshöhe der Auffahrkeile (cm)";
    const height=document.createElement("input");
    height.type="number"; height.min="1"; height.step="0.5";
    height.value=this._config.max_lift_cm ?? 10;
    height.style.cssText="display:block;width:100%;box-sizing:border-box;padding:12px;margin:8px 0";
    height.onchange=()=>{
      const value=height.valueAsNumber;
      if(!Number.isFinite(value)||value<1)return;
      const config={...this._config,max_lift_cm:value};
      this._config=config;
      this.dispatchEvent(new CustomEvent("config-changed",{detail:{config},bubbles:true,composed:true}));
    };
    this.shadowRoot.replaceChildren(label,select,hint,heightLabel,height);
  }
}
if (!customElements.get("smartcamper-level-card-editor")) customElements.define("smartcamper-level-card-editor",SmartCamperLevelCardEditor);
