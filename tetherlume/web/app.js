// Tetherlume Web v5 – Android im Browser per WebUSB (ADB + scrcpy Live-Video)
// Created by Marcel Molitor
const VERSION = "6.0-rc.1";
const english = new URLSearchParams(location.search).get("lang") === "en";
const translations = {"Browser nicht unterstützt":"Browser not supported","Nicht verbunden":"Disconnected","Fehler":"Error","Kein Gerät ausgewählt.":"No device selected.","Verbinde …":"Connecting …","USB-Schnittstelle wird geöffnet …":"Opening USB interface …","Verbunden":"Connected","ADB verbunden. Live-Bild wird gestartet …":"ADB connected. Starting live video …","Verbindung zum Handy verloren.":"Device connection lost.","Live verbunden":"Live connected","Verbunden · kein Bild":"Connected · no picture","Warte auf Live-Bild …":"Waiting for live video …","Verbunden · Bild-Modus":"Connected · still-image mode","Getrennt.":"Disconnected.","USB-Kabel getrennt.":"USB cable disconnected.","Android verbinden":"Connect Android","USB nicht verfügbar":"USB unavailable","Laden fehlgeschlagen":"Loading failed","☀ Display an":"☀ Screen on","◐ Display aus":"◐ Screen off","■ Aufnahme beenden":"■ Stop recording","● Aufnahme starten":"● Start recording","⤡ Vollbild beenden":"⤡ Exit fullscreen","⤢ Vollbild":"⤢ Fullscreen","Diagnose kopieren":"Copy diagnostics","✓ Diagnose kopiert":"✓ Diagnostics copied","Verfügbar":"Available","Nicht verfügbar":"Unavailable","Sicherer Browserkontext":"Secure browser context","USB-Schnittstelle":"USB interface","ADB-Bibliotheken":"ADB libraries","Videoaufnahme":"Video recording","ADB-Verbindung":"ADB connection","Bildmodus":"Video mode","Bildgröße":"Frame size","Aufnahme":"Recording","Einzelbilder":"Still images","Kein Bild":"No picture","Aktiv / Abschluss":"Active / finalizing","Inaktiv":"Inactive","USB-Geräteerkennung nicht verfügbar.":"USB device discovery unavailable.","Keine bereits freigegebenen USB-Geräte erkannt. Neue Geräte über Android verbinden auswählen.":"No previously authorized USB devices detected. Select Connect Android to choose a device.","Geräte konnten nicht abgefragt werden.":"Could not query USB devices."," bereits freigegebene USB-Geräte erkannt. Zum Verbinden bitte Android verbinden wählen.":" previously authorized USB devices detected. Select Connect Android to connect.","Auf dem iPhone geht es nicht (Apple erlaubt kein WebUSB). Öffne den Link am PC in Chrome oder Edge.":"WebUSB is unavailable on iPhone. Open this page in Chrome or Edge on a computer.","WebUSB fehlt. Öffne die Seite in Chrome oder Edge (PC/Mac oder Android-Handy mit OTG).":"WebUSB unavailable. Use Chrome or Edge on a computer or compatible Android device with OTG.","Bitte am entsperrten Handy „USB-Debugging zulassen“ bestätigen (Haken bei „Immer zulassen“).":"Unlock your phone and approve the USB debugging prompt.","Live-Server wird aufs Handy kopiert …":"Copying the live video server to your phone …","Live-Bild wird gestartet …":"Starting live video …","Kein Live-Bild nach 15 Sekunden. Bild-Modus wird versucht …":"No live video after 15 seconds. Trying still-image mode …","Dein Browser kann kein Live-Video dekodieren – Bild-Modus wird genutzt.":"Your browser cannot decode live video. Using still-image mode.","Live-Server wurde beendet. Klicke „Bild neu starten“.":"Live server stopped. Select Restart video.","Eine Dateiübertragung läuft bereits.":"A file transfer is already running.","Videoaufnahme fehlgeschlagen.":"Video recording failed.","Aufnahme konnte nicht abgeschlossen werden.":"Recording could not be finalized.","Aufnahme überschreitet das Speicherlimit. Kein unvollständiges Video wird exportiert.":"Recording exceeded the memory limit. No incomplete video will be exported.","Video-Download angefordert. Bitte Downloads prüfen.":"Video download requested. Check your downloads.","Lokale Videoaufnahme läuft · ohne Ton · maximal 5 Minuten.":"Local recording in progress · no audio · maximum five minutes.","Screenshot gespeichert ✓":"Screenshot saved ✓","Vollbild nicht möglich.":"Fullscreen unavailable.","Diagnose kopieren:":"Copy diagnostics:","Video wird abgeschlossen · ":"Finalizing video · "};
Object.assign(translations, {"Trennt …":"Disconnecting …","Akku":"Battery","Trennen":"Disconnect","Bildaktivität":"Frame activity","Neue Frames":"New frames","Keine neuen Frames seit mindestens 15 s":"No new frames for at least 15 s","Warte auf Frames":"Waiting for frames","Videostream beendet. Bild-Modus wird versucht …":"Video stream ended. Trying still-image mode …","Live-Server beendet. Bild-Modus wird versucht …":"Live server stopped. Trying still-image mode …","Am Handy: Zweites Android per OTG-Adapter anstecken und „Android verbinden“ tippen – oder den Link am PC öffnen.":"On your phone, connect a second Android device via OTG and select Connect Android, or open this link on a computer.","Bereit. Handy per USB anstecken und auf „Android verbinden“ klicken.":"Ready. Connect your phone via USB and select Connect Android.","Android ist zu alt für Live-Video (mind. Android 5). Bild-Modus wird genutzt.":"Android is too old for live video (Android 5 minimum). Using still-image mode.","Display-Ausschaltbefehl gesendet.":"Screen-off command sent.","Display-Einschaltbefehl gesendet.":"Screen-on command sent.","Gerät":"Device","(keine Ausgabe)":"(no output)","APK auf dem verbundenen Android installieren?\n":"Install APK on the connected Android device?\n","Datei nach Android/Download übertragen? Gleichnamige Dateien können überschrieben werden.\n":"Transfer file to Android/Download? Existing files with the same name may be overwritten.\n"});
const translationFragments = [["Bibliotheken konnten nicht geladen werden (","Could not load libraries ("],["). Prüfe Internet/Adblocker und lade neu.","). Check your internet connection and content blocker, then reload."],["USB ist belegt oder gesperrt: ","USB is busy or blocked: "],["Keine Antwort vom Handy: ","No response from phone: "],["Verbindung fehlgeschlagen: ","Connection failed: "],[". Klicke ins Bild zum Steuern, tippe zum Schreiben.",". Click the screen to control it and type to enter text."],["Videostream beendet: ","Video stream stopped: "],["Live-Video nicht möglich (","Live video unavailable ("],["). Wechsle in den Bild-Modus …","). Switching to still-image mode …"],["Taste fehlgeschlagen: ","Key press failed: "],["Text senden fehlgeschlagen: ","Text transfer failed: "],["Befehl fehlgeschlagen: ","Command failed: "],["Bild-Modus: ","Still-image mode: "],[". Bitte Handy entsperren und Bild neu starten.",". Unlock your phone and restart video."],[" wird übertragen …"," is being transferred …"],["Übertragung: ","Transfer: "],[" wird installiert …"," is being installed …"],[" installiert ✓"," installed ✓"],["Installation: ","Installation: "],[" wurde nach Download übertragen ✓"," transferred to Download ✓"],["Übertragung fehlgeschlagen: ","Transfer failed: "],[". Eine unvollständige Datei kann auf dem Gerät verbleiben.",". An incomplete file may remain on the device."],["Displaysteuerung fehlgeschlagen: ","Screen control failed: "],["Aufnahme nicht möglich: ","Recording unavailable: "],["Screenshot fehlgeschlagen: ","Screenshot failed: "]];
function tr(text) { if (!english) return text; if (Object.hasOwn(translations,text)) return translations[text]; return translationFragments.reduce((out,[from,to])=>out.replace(from,to),text); }

const SERVER_VERSION = "3.3.3";
const SERVER_FILE = "scrcpy-server-v3.3.3";
const LIBS = {
  adb: "https://esm.sh/@yume-chan/adb@2.6.4",
  webusb: "https://esm.sh/@yume-chan/adb-daemon-webusb@2.3.2",
  cred: "https://esm.sh/@yume-chan/adb-credential-web@2.1.0",
  adbScrcpy: "https://esm.sh/@yume-chan/adb-scrcpy@2.3.2",
  scrcpy: "https://esm.sh/@yume-chan/scrcpy@2.3.0",
  decoder: "https://esm.sh/@yume-chan/scrcpy-decoder-webcodecs@2.5.3",
};

const $ = (id) => document.getElementById(id);
const ui = {
  connect: $("connect"), disconnect: $("disconnect"), state: $("connection-state"),
  note: $("direct-note"), screen: $("screen"), placeholder: $("placeholder"),
  stage: $("stage"), fallbackImg: $("fallback-img"), info: $("device-info"),
  fps: $("fps"), help: $("help-box"), quality: $("quality"), drop: $("drop-hint"),
};
const controls = [...document.querySelectorAll("[data-needs-device]")];

let L;                       // geladene Bibliotheken
let manager, device, adb, client, decoder, canvas;
let mode = "none";           // "live" | "fallback" | "none"
let epoch = 0;
let stopping = null;
let connecting = false;
let pendingConnection;
let cancelAuthentication;
const log = [];

function message(text, kind = "info") {
  ui.note.textContent = tr(text);
  ui.note.dataset.kind = kind;
  log.push(new Date().toLocaleTimeString("de-DE") + " " + text);
  if (log.length > 60) log.shift();
  console.info("[Tetherlume]", text);
}
function setState(text, kind) { ui.state.textContent = tr(text); ui.state.dataset.kind = kind || ""; }
function enable(on) {
  controls.forEach((b) => (b.disabled = !on));
  if (restartPending) { $("btn-restart").disabled = true; $("btn-screen").disabled = true; }
  ui.disconnect.disabled = !on;
  ui.connect.disabled = on || !L || connecting || !!stopping;
  syncRecordingButton();
}
function showHelp(key) {
  document.querySelectorAll("[data-help]").forEach((el) => (el.hidden = el.dataset.help !== key));
  ui.help.hidden = !key;
  if (key) ui.help.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

// ---------- Bibliotheken laden ----------
async function loadLibs() {
  if (!window.isSecureContext || !navigator.usb) {
    setState("Browser nicht unterstützt", "bad");
    ui.connect.textContent = tr("USB nicht verfügbar");
    message(/iPhone|iPad/i.test(navigator.userAgent) ? "Auf dem iPhone geht es nicht (Apple erlaubt kein WebUSB). Öffne den Link am PC in Chrome oder Edge." : "WebUSB fehlt. Öffne die Seite in Chrome oder Edge (PC/Mac oder Android-Handy mit OTG).", "bad");
    showHelp("browser");
    return;
  }
  try {
    const [adbM, usbM, credM, asM, sM, dM] = await Promise.all([
      import(LIBS.adb), import(LIBS.webusb), import(LIBS.cred),
      import(LIBS.adbScrcpy), import(LIBS.scrcpy), import(LIBS.decoder),
    ]);
    L = { ...adbM, ...usbM, CredentialStore: credM.default, ...asM, ...sM, ...dM };
    manager = L.AdbDaemonWebUsbDeviceManager.BROWSER;
    if (!manager) throw new Error("WebUSB-Manager nicht verfügbar");
    ui.connect.disabled = false;
    ui.connect.textContent = tr("Android verbinden");
    setState("Nicht verbunden");
    const isMobile = /Android|Mobile/i.test(navigator.userAgent);
    message(isMobile ? "Am Handy: Zweites Android per OTG-Adapter anstecken und „Android verbinden“ tippen – oder den Link am PC öffnen." : "Bereit. Handy per USB anstecken und auf „Android verbinden“ klicken.");
    // Known devices are shown locally; connecting always requires explicit user action.
    refreshUsbDevices();

  } catch (e) {
    ui.connect.textContent = tr("Laden fehlgeschlagen");
    setState("Fehler", "bad");
    message("Bibliotheken konnten nicht geladen werden (" + e.message + "). Prüfe Internet/Adblocker und lade neu.", "bad");
    showHelp("libs");
  }
}

let usbRefreshGeneration = 0;
async function refreshUsbDevices() {
  const panel = $("usb-known");
  if (!panel) return;
  const generation = ++usbRefreshGeneration;
  if (!manager) { panel.textContent = tr("USB-Geräteerkennung nicht verfügbar."); return; }
  try {
    const known = await manager.getDevices();
    if (generation !== usbRefreshGeneration) return;
    panel.textContent = known.length ? known.length + tr(" bereits freigegebene USB-Geräte erkannt. Zum Verbinden bitte Android verbinden wählen.") : tr("Keine bereits freigegebenen USB-Geräte erkannt. Neue Geräte über Android verbinden auswählen.");
  } catch {
    if (generation === usbRefreshGeneration) panel.textContent = tr("Geräte konnten nicht abgefragt werden.");
  }
}
$("usb-refresh")?.addEventListener("click", refreshUsbDevices);
navigator.usb?.addEventListener("connect", refreshUsbDevices);
navigator.usb?.addEventListener("disconnect", refreshUsbDevices);

// ---------- Verbinden ----------
async function connect() {
  if (stopping || adb || connecting || !manager) return;
  connecting = true;
  ui.connect.disabled = true;
  showHelp(null);
  const token = ++epoch;
  let connection;
  try {
    try {
      device = await manager.requestDevice();
    } catch (e) {
      if (e?.name === "NotFoundError") device = undefined; else throw e;
    }
    if (!device) {
      message("Kein Gerät ausgewählt.", "warn");
      showHelp("notlisted");
      ui.connect.disabled = false;
      return;
    }
    setState("Verbinde …", "busy");
    message("USB-Schnittstelle wird geöffnet …");
    connection = await device.connect();
    if (token !== epoch) { try { await connection.close?.(); } catch {} return; }
    pendingConnection = connection;
    ui.disconnect.disabled = false;
    ui.disconnect.textContent = english ? "Cancel connection" : "Verbindung abbrechen";
    message("Bitte am entsperrten Handy „USB-Debugging zulassen“ bestätigen (Haken bei „Immer zulassen“).", "warn");
    const authentication = L.AdbDaemonTransport.authenticate({
      serial: device.serial,
      connection,
      credentialStore: new L.CredentialStore("Tetherlume"),
    });
    let authTimer;
    let abandoned = false;
    const cancelled = new Promise((_,reject) => {
      cancelAuthentication = () => { abandoned = true; reject(new Error("Authentication cancelled")); };
      authTimer = setTimeout(() => { abandoned = true; reject(new Error("Authentication timeout")); }, 60000);
    });
    authentication.then(late => { if (abandoned) Promise.resolve().then(() => late.close()).catch(() => {}); }, () => {});
    let transport;
    try { transport = await Promise.race([authentication,cancelled]); }
    finally { clearTimeout(authTimer); cancelAuthentication = undefined; pendingConnection = undefined; }
    if (token !== epoch) { try { await transport.close(); } catch {} return; }
    adb = new L.Adb(transport);
    ui.disconnect.textContent = tr("Trennen");
    enable(true);
    setState("Verbunden", "ok");
    message("ADB verbunden. Live-Bild wird gestartet …");
    loadDeviceInfo();
    transport.disconnected?.then?.(() => { if (adb?.transport === transport) { stop(); message("Verbindung zum Handy verloren.", "warn"); } });
    await startLive(token);
  } catch (e) {
    console.error(e);
    const msg = String(e?.message || e);
    if (!adb && connection) { try { await connection.close?.(); } catch {} }
    if (token !== epoch) return;
    await stop(true);
    if (/claim|in use|busy|Unable to claim|Access denied/i.test(msg) || e?.name === "NetworkError" || e?.name === "SecurityError") {
      message("USB ist belegt oder gesperrt: " + msg, "bad");
      showHelp("busy");
    } else if (/timeout|timed out|closed unexpectedly/i.test(msg)) {
      message("Keine Antwort vom Handy: " + msg, "bad");
      showHelp("auth");
    } else {
      message("Verbindung fehlgeschlagen: " + msg, "bad");
      showHelp("general");
    }
  } finally {
    connecting = false;
    pendingConnection = undefined;
    cancelAuthentication = undefined;
    ui.disconnect.textContent = english ? "Disconnect" : "Trennen";
    ui.disconnect.disabled = !adb || !!stopping;
    ui.connect.disabled = !!adb || !!stopping || !manager;
  }
}

function parseBatteryLevel(raw) {
  const match = String(raw ?? "").match(/^\s*level:\s*(\d{1,3})\s*$/m);
  if (!match) return null;
  const level = Number(match[1]);
  return level >= 0 && level <= 100 ? level : null;
}
async function loadDeviceInfo() {
  const session = adb;
  try {
    const run = (c) => session.subprocess.noneProtocol.spawnWaitText(c).then((t) => t.trim());
    const [brand, model, release, sdk, battery] = await Promise.all([
      session.getProp("ro.product.manufacturer"), session.getProp("ro.product.model"),
      session.getProp("ro.build.version.release"), session.getProp("ro.build.version.sdk"),
      run("dumpsys battery | grep level").catch(() => ""),
    ]);
    if (adb !== session || stopping) return;
    const lvl = parseBatteryLevel(battery);
    ui.info.innerHTML = "";
    const rows = [["Gerät", `${brand} ${model}`], ["Android", `${release} (API ${sdk})`]];
    if (lvl !== null) rows.push(["Akku", lvl + " %"]);
    for (const [k, v] of rows) {
      const dt = document.createElement("dt"); dt.textContent = tr(k);
      const dd = document.createElement("dd"); dd.textContent = v;
      if (k === "Akku") {
        const meter = document.createElement("meter");
        meter.min = 0; meter.max = 100; meter.low = 20; meter.high = 60; meter.optimum = 100;
        meter.value = lvl; meter.setAttribute("aria-label",tr("Akku"));
        dd.append(meter);
      }
      ui.info.append(dt, dd);
    }
    ui.info.hidden = false;
    if (Number(sdk) < 21) message("Android ist zu alt für Live-Video (mind. Android 5). Bild-Modus wird genutzt.", "warn");
  } catch {}
}

// ---------- Live-Video über scrcpy ----------
function qualityOptions() {
  const [maxSize, bitRate, fps] = ui.quality.value.split(",").map(Number);
  return { maxSize, videoBitRate: bitRate, maxFps: fps };
}

async function recoverVideo(token, reason) {
  if (token !== epoch || !adb || stopping || mode !== "live") return;
  const next = ++epoch;
  stopRecording();
  mode = "none";
  syncRecordingButton();
  message(reason, "warn");
  const previous = client, previousDecoder = decoder;
  client = decoder = canvas = undefined;
  ui.fps.textContent = "";
  ui.screen.replaceChildren();
  ui.screen.hidden = true;
  ui.placeholder.hidden = false;
  $("btn-screen").disabled = true;
  try { previousDecoder?.dispose(); } catch {}
  try { await previous?.close(); } catch {}
  if (next === epoch && adb && !stopping) {
    $("btn-restart").disabled = false;
    void startFallback(next);
  }
}

async function startLive(token) {
  if (!("VideoDecoder" in window)) {
    message("Dein Browser kann kein Live-Video dekodieren – Bild-Modus wird genutzt.", "warn");
    void startFallback(token); return;
  }
  try {
    message("Live-Server wird aufs Handy kopiert …");
    const download = new AbortController();
    const downloadTimer = setTimeout(() => download.abort(), 20000);
    let buf;
    try {
      const response = await fetch(SERVER_FILE, { cache: "no-cache", signal: download.signal });
      if (!response.ok) throw new Error("Server-Datei: HTTP " + response.status);
      buf = new Uint8Array(await response.arrayBuffer());
    } catch (error) {
      if (download.signal.aborted) throw new Error(english ? "Server download timed out" : "Zeitlimit für Server-Download erreicht");
      throw error;
    } finally { clearTimeout(downloadTimer); }
    if (buf.length < 50000) throw new Error("Server-Datei fehlt");
    if (token !== epoch || !adb) return;
    await L.AdbScrcpyClient.pushServer(adb, new ReadableStream({ start(c) { c.enqueue(buf); c.close(); } }));
    if (token !== epoch) return;

    const options = new L.AdbScrcpyOptions3_3_3({
      audio: false,
      control: true,
      stayAwake: true,
      clipboardAutosync: false,
      videoCodec: "h264",
      ...qualityOptions(),
    });
    message("Live-Bild wird gestartet …");
    const started = await L.AdbScrcpyClient.start(adb, L.DefaultServerPath, options);
    if (token !== epoch) { try { await started.close(); } catch {} return; }
    client = started;
    // Server-Ausgabe ins Diagnose-Log
    client.output.pipeTo(new WritableStream({ write(line) { log.push("[server] " + line); if (log.length > 60) log.shift(); } })).catch(() => {});

    const video = await started.videoStream;
    if (token !== epoch) return;
    if (!video) throw new Error("Kein Videostream");
    const Renderer = L.WebGLVideoFrameRenderer?.isSupported ? L.WebGLVideoFrameRenderer : L.BitmapVideoFrameRenderer;
    const renderer = new Renderer();
    canvas = renderer.canvas;
    canvas.id = "live-canvas";
    canvas.tabIndex = 0;
    canvas.setAttribute("aria-label", "Android-Bildschirm – klicken zum Steuern");
    ui.screen.replaceChildren(canvas);
    decoder = new L.WebCodecsVideoDecoder({ codec: video.metadata.codec, renderer });
    let first = true;
    const watchdog = setTimeout(() => {
      if (token === epoch && mode === "live" && first) {
        void recoverVideo(token, "Kein Live-Bild nach 15 Sekunden. Bild-Modus wird versucht …");
      }
    }, 15000);
    decoder.sizeChanged(({ width, height }) => {
      if (token !== epoch) return;
      ui.stage.classList.toggle("landscape", width > height);
      if (first) { first = false; clearTimeout(watchdog); setState("Live verbunden", "ok"); message(`Live! ${video.metadata.deviceName || "Android"} · ${width} × ${height}. Klicke ins Bild zum Steuern, tippe zum Schreiben.`, "ok"); }
    });
    video.stream.pipeTo(decoder.writable).then(() => { clearTimeout(watchdog); void recoverVideo(token, "Videostream beendet. Bild-Modus wird versucht …"); }, (e) => { clearTimeout(watchdog); void recoverVideo(token, "Videostream beendet: " + e.message); });
    client.exited.then(() => { clearTimeout(watchdog); void recoverVideo(token, "Live-Server beendet. Bild-Modus wird versucht …"); }, () => { clearTimeout(watchdog); void recoverVideo(token, "Live-Server beendet. Bild-Modus wird versucht …"); });

    mode = "live";
    syncRecordingButton();
    ui.placeholder.hidden = true;
    ui.screen.hidden = false;
    ui.fallbackImg.hidden = true;
    if (first) setState("Warte auf Live-Bild …", "busy");
    bindInput(canvas);
    fpsMeter(token);
    thanksLater(token);
    canvas.focus({ preventScroll: true });
  } catch (e) {
    console.error(e);
    const out = e?.output ? " | " + e.output.slice(-3).join(" / ") : "";
    if (token !== epoch) return;
    log.push("Live-Fehler: " + e.message + out);
    const failed = client; client = undefined;
    try { decoder?.dispose(); } catch {}
    decoder = canvas = undefined;
    try { await failed?.close(); } catch {}
    if (token !== epoch) return;
    message("Live-Video nicht möglich (" + e.message + "). Wechsle in den Bild-Modus …", "warn");
    void startFallback(token);
  }
}

let frameHealth = "unknown";
function frameActivity(count, previous, quietMs) {
  if (!Number.isFinite(count) || count < 0) return "unknown";
  if (count > previous) return "active";
  return quietMs >= 15000 ? "quiet" : "waiting";
}
function fpsMeter(token) {
  let last = 0, lastSample = performance.now(), lastFrame = lastSample;
  frameHealth = "waiting";
  const t = setInterval(() => {
    if (token !== epoch || !decoder || mode !== "live") {
      clearInterval(t);
      if (token === epoch) { ui.fps.textContent = ""; frameHealth = "unknown"; }
      return;
    }
    const now = performance.now(), n = decoder.framesRendered;
    if (document.hidden) {
      last = Number.isFinite(n) ? n : 0;
      lastSample = lastFrame = now;
      frameHealth = "waiting";
      return;
    }
    if (n > last || now-lastSample > 3000) lastFrame = now;
    frameHealth = frameActivity(n,last,now-lastFrame);
    ui.fps.textContent = Number.isFinite(n) ? Math.max(0,Math.round((n-last)*1000/Math.max(1,now-lastSample)))+" FPS" : "— FPS";
    last = Number.isFinite(n) ? n : 0;
    lastSample = now;
  },1000);
}

// ---------- Dezente Spendenbitte (nach 4 Min. erfolgreicher Nutzung, max. alle 7 Tage) ----------
function thanksLater(token) {
  let last = 0; try { last = Number(localStorage.getItem("tetherlume.thanks")) || 0; } catch {}
  if (Date.now() - last < 7 * 864e5) return;
  setTimeout(() => {
    if (token !== epoch || mode !== "live") return;
    $("thanks").hidden = false;
    try { localStorage.setItem("tetherlume.thanks", String(Date.now())); } catch {}
  }, 4 * 60 * 1000);
}
$("thanks-close").onclick = () => ($("thanks").hidden = true);
$("thanks-pay").onclick = () => setTimeout(() => ($("thanks").hidden = true), 500);

// ---------- Eingaben ----------
function point(e, target = canvas) {
  if (!target) return null;
  const r = target.getBoundingClientRect();
  const w = target.width, h = target.height;
  if (!(w > 0 && h > 0 && r.width > 0 && r.height > 0)) return null;
  const scale = Math.min(r.width / w, r.height / h);
  const ox = (r.width - w * scale) / 2, oy = (r.height - h * scale) / 2;
  const rawX = (e.clientX - r.left - ox) / scale;
  const rawY = (e.clientY - r.top - oy) / scale;
  if (!Number.isFinite(rawX) || !Number.isFinite(rawY)) return null;
  return { x: Math.max(0, Math.min(w - 1, Math.round(rawX))), y: Math.max(0, Math.min(h - 1, Math.round(rawY))), w, h, inside: rawX >= 0 && rawY >= 0 && rawX < w && rawY < h };
}

function bindInput(el) {
  const A = L.AndroidMotionEventAction;
  const session = client;
  const active = new Map();
  const current = () => client === session && canvas === el && mode === "live" && !!session?.controller;
  function transmit(action, e, p) {
    if (!current() || !p) return;
    const pointerId = e.pointerType === "mouse" ? L.ScrcpyPointerId.Finger : BigInt(e.pointerId);
    session.controller.injectTouch({
      action, pointerId, pointerX: p.x, pointerY: p.y, videoWidth: p.w, videoHeight: p.h,
      pressure: action === A.Up || action === (A.Cancel ?? 3) ? 0 : 1,
      actionButton: 0, buttons: 0,
    }).catch(() => {});
  }
  function finish(e, cancel = false) {
    const saved = active.get(e.pointerId);
    if (!saved) return;
    active.delete(e.pointerId);
    transmit(cancel ? (A.Cancel ?? 3) : A.Up, saved.event, cancel ? saved.point : point(e, el) || saved.point);
  }
  el.addEventListener("pointerdown", (e) => {
    if (!current()) return;
    if (e.button === 2) { e.preventDefault(); key(4); return; }
    if (e.button === 1) { e.preventDefault(); key(3); return; }
    if (e.button !== 0 || active.has(e.pointerId)) return;
    const p = point(e, el);
    if (!p?.inside) return;
    el.focus({ preventScroll: true });
    try { el.setPointerCapture(e.pointerId); } catch { return; }
    e.preventDefault();
    active.set(e.pointerId, {event:e, point:p});
    transmit(A.Down, e, p);
  });
  el.addEventListener("pointermove", (e) => {
    if (!active.has(e.pointerId)) return;
    const p = point(e, el);
    if (!p) return;
    active.set(e.pointerId, {event:e, point:p});
    transmit(A.Move, e, p);
  });
  el.addEventListener("pointerup", (e) => finish(e));
  el.addEventListener("pointercancel", (e) => finish(e, true));
  el.addEventListener("lostpointercapture", (e) => finish(e, true));
  el.addEventListener("contextmenu", (e) => e.preventDefault());
  el.addEventListener("wheel", (e) => {
    if (!current()) return;
    const p = point(e, el);
    if (!p?.inside) return;
    e.preventDefault();
    const factor = e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? el.clientHeight || 800 : 1;
    const clamp = (v) => Math.max(-1, Math.min(1, v));
    session.controller.injectScroll({
      pointerX: p.x, pointerY: p.y, videoWidth: p.w, videoHeight: p.h,
      scrollX: clamp(-e.deltaX * factor / 100), scrollY: clamp(-e.deltaY * factor / 100), buttons: 0,
    }).catch(() => {});
  }, { passive: false });
  el.addEventListener("keydown", (e) => { if (current()) onKey(e); });
  el.addEventListener("paste", (e) => { const t = e.clipboardData?.getData("text"); if (current() && t) { e.preventDefault(); sendText(t); } });
}

const KEYMAP = {
  Backspace: 67, Delete: 112, Enter: 66, Tab: 61, Escape: 111,
  ArrowUp: 19, ArrowDown: 20, ArrowLeft: 21, ArrowRight: 22,
  Home: 122, End: 123, PageUp: 92, PageDown: 93,
};
function navigationShortcut(e, enabled) {
  if (!enabled || e.isComposing || e.repeat || e.ctrlKey || e.metaKey || e.shiftKey || !e.altKey || e.getModifierState?.("AltGraph")) return null;
  return ({ArrowLeft:4,ArrowUp:3,ArrowRight:187})[e.key] ?? null;
}
function onKey(e) {
  const shortcut = navigationShortcut(e, document.getElementById("nav-shortcuts")?.checked);
  if (shortcut !== null && adb && !stopping && (mode === "live" || mode === "fallback")) { e.preventDefault(); void key(shortcut); return; }
  if (e.isComposing || e.keyCode === 229) return;
  if (e.ctrlKey && e.key.toLowerCase() === "v") return; // Einfügen über paste-Event
  if (e.ctrlKey || e.metaKey || e.altKey) {
    if (e.ctrlKey && /^[acxzy]$/i.test(e.key)) { e.preventDefault(); keyCombo(e.key.toLowerCase()); }
    return;
  }
  if (KEYMAP[e.key]) { e.preventDefault(); key(KEYMAP[e.key]); return; }
  if (e.key.length === 1) { e.preventDefault(); sendText(e.key); }
}

async function key(code) {
  if (mode === "fallback") return shell("input keyevent " + code);
  if (!client?.controller) return;
  const D = L.AndroidKeyEventAction;
  try {
    await client.controller.injectKeyCode({ action: D.Down, keyCode: code, repeat: 0, metaState: 0 });
    await client.controller.injectKeyCode({ action: D.Up, keyCode: code, repeat: 0, metaState: 0 });
  } catch (e) { message("Taste fehlgeschlagen: " + e.message, "warn"); }
}
async function keyCombo(letter) {
  // Strg + Buchstabe (META_CTRL_ON = 0x1000, KEYCODE_A = 29)
  const code = 29 + letter.charCodeAt(0) - 97;
  const D = L.AndroidKeyEventAction;
  if (!client?.controller) return;
  await client.controller.injectKeyCode({ action: D.Down, keyCode: code, repeat: 0, metaState: 0x1000 }).catch(() => {});
  await client.controller.injectKeyCode({ action: D.Up, keyCode: code, repeat: 0, metaState: 0x1000 }).catch(() => {});
}

async function sendText(text) {
  if (!text) return;
  if (mode === "fallback") return shell("input text '" + text.replace(/ /g, "%s").replace(/'/g, "'\\''") + "'");
  if (!client?.controller) return;
  try {
    if (/^[\x20-\x7e]*$/.test(text)) await client.controller.injectText(text);
    else await client.controller.setClipboard({ sequence: 0n, paste: true, content: text }); // Umlaute, Emojis
  } catch (e) { message("Text senden fehlgeschlagen: " + e.message, "warn"); }
}

async function shell(cmd) {
  const session = adb;
  if (!session || stopping) return "";
  try { const result = await session.subprocess.noneProtocol.spawnWaitText(cmd); return adb === session && !stopping ? result : ""; }
  catch (e) { if (adb === session && !stopping) message("Befehl fehlgeschlagen: " + e.message, "warn"); return ""; }
}

// ---------- Bild-Modus (Fallback ohne Video) ----------
async function capturePng(session = adb, token = epoch) {
  const current = () => !!session && adb === session && token === epoch && !stopping;
  if (!current()) throw new Error("Session ended");
  const valid = (b) => b?.length > 8 && b[0] === 137 && b[1] === 80;
  let bytes;
  try { bytes = await session.subprocess.noneProtocol.spawnWait(["screencap", "-p"]); } catch {}
  if (!current()) throw new Error("Session ended");
  if (!valid(bytes)) {
    const txt = await session.subprocess.noneProtocol.spawnWaitText("screencap -p | base64");
    if (!current()) throw new Error("Session ended");
    bytes = Uint8Array.from(atob(txt.replace(/\s/g, "")), (c) => c.charCodeAt(0));
  }
  if (!valid(bytes)) throw new Error("Kein Bild erhalten – Handy entsperren");
  return new Blob([bytes], { type: "image/png" });
}

async function startFallback(token) {
  const session = adb;
  if (!session || stopping || token !== epoch) return;
  stopRecording();
  mode = "fallback";
  syncRecordingButton();
  ui.placeholder.hidden = true;
  ui.screen.hidden = true;
  ui.fallbackImg.hidden = false;
  setState("Verbunden · Bild-Modus", "warn");
  let url, fails = 0;
  const img = ui.fallbackImg;
  let down;
  const pt = (e) => {
    const r = img.getBoundingClientRect();
    return [Math.round((e.clientX - r.left) * img.naturalWidth / r.width), Math.round((e.clientY - r.top) * img.naturalHeight / r.height)];
  };
  img.onpointerdown = (e) => { img.setPointerCapture(e.pointerId); down = pt(e); e.preventDefault(); };
  img.onpointerup = (e) => {
    if (!down) return; const a = down, b = pt(e); down = undefined;
    shell(Math.hypot(a[0] - b[0], a[1] - b[1]) < 12 ? `input tap ${b[0]} ${b[1]}` : `input swipe ${a[0]} ${a[1]} ${b[0]} ${b[1]} 300`);
  };
  img.onpointercancel = img.onlostpointercapture = () => { down = undefined; };
  img.onkeydown = onKey;
  while (token === epoch && mode === "fallback") {
    try {
      const blob = await capturePng(session, token);
      if (token !== epoch) { if (url) URL.revokeObjectURL(url); return; }
      const next = URL.createObjectURL(blob);
      img.src = next;
      try { await img.decode(); } catch (e) { URL.revokeObjectURL(next); throw e; }
      if (token !== epoch || mode !== "fallback") { URL.revokeObjectURL(next); if (url) URL.revokeObjectURL(url); return; }
      if (url) URL.revokeObjectURL(url);
      url = next; fails = 0;
      ui.stage.classList.toggle("landscape", img.naturalWidth > img.naturalHeight);
    } catch (e) {
      if (token !== epoch || mode !== "fallback") { if (url) URL.revokeObjectURL(url); return; }
      if (++fails >= 3) { mode = "none"; img.removeAttribute("src"); img.hidden = true; ui.placeholder.hidden = false; if (url) URL.revokeObjectURL(url); syncRecordingButton(); setState("Verbunden · kein Bild", "warn"); message("Bild-Modus: " + e.message + ". Bitte Handy entsperren und Bild neu starten.", "bad"); return; }
    }
    await new Promise((r) => setTimeout(r, 400));
  }
  if (url) URL.revokeObjectURL(url);
}

// ---------- Trennen ----------
async function stop(silent) {
  if (stopping) return stopping;
  stopping = stopSession(silent);
  try { await stopping; } finally { stopping = null; enable(false); }
}
async function stopSession(silent) {
  stopRecording();
  epoch++;
  controls.forEach(b => b.disabled = true);
  ui.connect.disabled = true;
  ui.disconnect.disabled = true;
  mode = "none";
  try { decoder?.dispose(); } catch {}
  decoder = undefined;
  try { await client?.close(); } catch {}
  client = undefined;
  try { await adb?.close(); } catch {}
  adb = undefined;
  device = undefined;
  canvas = undefined;
  screenOff = false;
  $("btn-screen").textContent = tr("◐ Display aus");
  ui.screen.replaceChildren();
  ui.screen.hidden = true;
  ui.fallbackImg.hidden = true;
  ui.fallbackImg.removeAttribute("src");
  ui.placeholder.hidden = false;
  ui.info.hidden = true;
  ui.info.replaceChildren();
  $("shell-input").value = "";
  $("shell-output").textContent = english ? "Commands run directly on your phone." : "Befehle werden direkt auf deinem Handy ausgeführt.";
  $("text-input").value = "";
  ui.fps.textContent = "";
  ui.stage.classList.remove("landscape");
  setState("Nicht verbunden");
  if (!silent) message("Getrennt.");
}

// ---------- Dateien & APKs per Drag & Drop ----------
let transferBusy = false;
function safeTransferName(name) {
  const clean = name.replace(/[^\w.\-äöüÄÖÜß ]/g, "_").trim();
  if (!clean || clean === "." || clean === "..") throw new Error("Ungültiger Dateiname");
  return clean;
}
async function pushFile(file, session) {
  if (!session || adb !== session || stopping) return;
  const isApk = /\.apk$/i.test(file.name);
  if (isApk && !window.confirm(tr("APK auf dem verbundenen Android installieren?\n") + file.name)) return;
  const safe = safeTransferName(file.name);
  const target = isApk ? "/data/local/tmp/tetherlume-" + crypto.randomUUID() + ".apk" : "/sdcard/Download/" + safe;
  if (!isApk && !window.confirm(tr("Datei nach Android/Download übertragen? Gleichnamige Dateien können überschrieben werden.\n") + safe)) return;
  const current = () => adb === session && !stopping;
  if (!current()) return;
  message(file.name + " wird übertragen …");
  const sync = await session.sync();
  let sent = 0, last = 0;
  try {
    const source = file.stream().pipeThrough(new TransformStream({
      transform(chunk, controller) {
        if (!current()) throw new Error("Verbindung beendet");
        sent += chunk.byteLength;
        if (Date.now() - last >= 500) {
          last = Date.now();
          message("Übertragung: " + Math.floor(sent / Math.max(1, file.size) * 100) + " % · " + safe);
        }
        controller.enqueue(chunk);
      }
    }));
    if (!current()) throw new Error("Verbindung beendet");
    await sync.write({ filename: target, file: source });
  } finally { await sync.dispose(); }
  if (!current()) return;
  if (isApk) {
    message(safe + " wird installiert …");
    let out;
    try { out = await session.subprocess.noneProtocol.spawnWaitText(`pm install -r "${target}"`); }
    finally { try { await session.subprocess.noneProtocol.spawnWaitText(`rm "${target}"`); } catch {} }
    if (!current()) return;
    const ok = /^Success\s*$/m.test(out);
    message(ok ? safe + " installiert ✓" : "Installation: " + out.trim(), ok ? "ok" : "warn");
  } else {
    message(safe + " wurde nach Download übertragen ✓", "ok");
    try { await session.subprocess.noneProtocol.spawnWaitText(`am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d "file://${target}"`); } catch {}
  }
}
async function transferFiles(files) {
  if (!adb || stopping) return;
  if (transferBusy) { message("Eine Dateiübertragung läuft bereits.", "warn"); return; }
  const session = adb;
  transferBusy = true;
  try {
    for (const file of files) {
      if (adb !== session || stopping) break;
      try { await pushFile(file, session); }
      catch (err) {
        if (adb === session && !stopping) message("Übertragung fehlgeschlagen: " + err.message + ". Eine unvollständige Datei kann auf dem Gerät verbleiben.", "bad");
        break;
      }
    }
  } finally { transferBusy = false; }
}
ui.stage.addEventListener("dragover", (e) => { if (adb) { e.preventDefault(); ui.drop.hidden = false; } });
ui.stage.addEventListener("dragleave", () => (ui.drop.hidden = true));
ui.stage.addEventListener("drop", async (e) => {
  e.preventDefault(); ui.drop.hidden = true;
  await transferFiles([...e.dataTransfer.files]);
});
$("file-input").addEventListener("change", async (e) => {
  const files = [...e.target.files];
  e.target.value = "";
  await transferFiles(files);
});

// ---------- Buttons ----------
ui.connect.onclick = connect;
ui.disconnect.onclick = () => {
  if (connecting && !adb && pendingConnection && cancelAuthentication) {
    ++epoch;
    ui.disconnect.disabled = true;
    cancelAuthentication();
    setState("Nicht verbunden");
    message(english ? "Connection cancelled." : "Verbindung abgebrochen.", "warn");
    return;
  }
  void stop();
};
document.querySelectorAll("[data-key]").forEach((b) => (b.onclick = () => key(Number(b.dataset.key))));
$("btn-notify").onclick = () => mode === "live" ? client?.controller?.expandNotificationPanel() : shell("cmd statusbar expand-notifications");
$("btn-rotate").onclick = () => mode === "live" ? client?.controller?.rotateDevice() : null;
let screenOff = false;
let restartPending = false;
$("btn-screen").onclick = async () => {
  const active = client;
  if (mode !== "live" || !active?.controller || restartPending || stopping) return;
  const token = epoch, next = !screenOff, button = $("btn-screen");
  button.disabled = true;
  try {
    await active.controller.setScreenPowerMode(next ? 0 : 2);
    if (token !== epoch || active !== client) return;
    screenOff = next;
    button.textContent = screenOff ? tr("☀ Display an") : tr("◐ Display aus");
    message(screenOff ? "Display-Ausschaltbefehl gesendet." : "Display-Einschaltbefehl gesendet.", "ok");
  } catch (e) {
    if (token === epoch && active === client) message("Displaysteuerung fehlgeschlagen: " + e.message, "warn");
  } finally {
    if (token === epoch && active === client && !stopping) button.disabled = false;
  }
};
$("btn-restart").onclick = async () => {
  if (!adb || restartPending || stopping) return;
  stopRecording();
  restartPending = true;
  const token = ++epoch, previous = client, previousDecoder = decoder;
  $("btn-restart").disabled = true;
  $("btn-screen").disabled = true;
  mode = "none";
  client = decoder = canvas = undefined;
  try {
    try { previousDecoder?.dispose(); } catch {}
    try { await previous?.close(); } catch {}
    if (token !== epoch || !adb || stopping) return;
    await startLive(token);
  } finally {
    restartPending = false;
    syncRecordingButton();
    if (adb && !stopping) {
      $("btn-restart").disabled = false;
      $("btn-screen").disabled = mode !== "live";
    }
  }
};
// Local silent recording; memory and duration limits protect the browser.
let recording = null;
const recordButton = () => $("btn-record");
function recordingTime(ms) {
  const seconds = Math.max(0, Math.floor(ms / 1000));
  return String(Math.floor(seconds / 60)).padStart(2, "0") + ":" + String(seconds % 60).padStart(2, "0");
}
function updateRecordingStatus() {
  const status = $("record-status");
  if (!status) return;
  const r = recording;
  status.hidden = !r;
  if (r) status.textContent = (r.recorder.state === "recording" ? "● REC " : tr("Video wird abgeschlossen · ")) + recordingTime(performance.now() - r.startedAt) + " · " + (r.bytes / 1048576).toFixed(1) + " MiB";
}
function syncRecordingButton() {
  updateRecordingStatus();
  const b = recordButton();
  if (!b) return;
  b.disabled = recording ? recording.recorder.state !== "recording" : !(mode === "live" && canvas?.captureStream && typeof MediaRecorder !== "undefined" && !stopping && !restartPending);
  b.textContent = recording ? tr("■ Aufnahme beenden") : tr("● Aufnahme starten");
  b.setAttribute("aria-pressed", String(!!recording));
}
function stopRecording() {
  const r = recording;
  if (!r) return;
  try { if (r.recorder.state === "recording" || r.recorder.state === "paused") r.recorder.stop(); }
  catch { r.failed = true; clearTimeout(r.timer); clearInterval(r.ticker); r.stream.getTracks().forEach(t => t.stop()); if (recording === r) recording = null; message("Aufnahme konnte nicht abgeschlossen werden.", "warn"); }
  syncRecordingButton();
}
function beginRecording() {
  if (recording) { stopRecording(); return; }
  if (mode !== "live" || !canvas?.width || !canvas?.height || stopping || restartPending || typeof MediaRecorder === "undefined") return;
  let stream;
  try {
    stream = canvas.captureStream(30);
    const mimeType = ["video/webm;codecs=vp8","video/webm"].find(t => MediaRecorder.isTypeSupported(t));
    if (!mimeType) throw new Error("WebM-Aufnahme nicht unterstützt");
    const recorder = new MediaRecorder(stream, {mimeType, videoBitsPerSecond: 4000000});
    const r = {recorder, stream, chunks:[], bytes:0, failed:false, timer:null, ticker:null, startedAt:performance.now()};
    recorder.ondataavailable = e => {
      if (!e.data.size || r.failed) return;
      if (r.bytes + e.data.size > 128 * 1024 * 1024) { r.failed = true; message("Aufnahme überschreitet das Speicherlimit. Kein unvollständiges Video wird exportiert.", "warn"); stopRecording(); return; }
      r.chunks.push(e.data); r.bytes += e.data.size;
      if (r.bytes >= 120 * 1024 * 1024) stopRecording();
    };
    recorder.onerror = () => { r.failed = true; message("Videoaufnahme fehlgeschlagen.", "warn"); stopRecording(); };
    recorder.onstop = () => {
      clearTimeout(r.timer);
      clearInterval(r.ticker);
      stream.getTracks().forEach(t => t.stop());
      if (recording === r) recording = null;
      syncRecordingButton();
      if (r.failed || !r.bytes) return;
      const blob = new Blob(r.chunks, {type:"video/webm"});
      const url = URL.createObjectURL(blob), a = document.createElement("a");
      a.href = url; a.download = "tetherlume-" + new Date().toISOString().replace(/[:.]/g,"-") + ".webm";
      a.click(); setTimeout(() => URL.revokeObjectURL(url), 30000);
      message("Video-Download angefordert. Bitte Downloads prüfen.", "ok");
    };
    recorder.start(1000);
    recording = r;
    r.timer = setTimeout(stopRecording, 5 * 60 * 1000);
    r.ticker = setInterval(updateRecordingStatus, 500);
    syncRecordingButton();
    message("Lokale Videoaufnahme läuft · ohne Ton · maximal 5 Minuten.", "ok");
  } catch(e) { stream?.getTracks().forEach(t=>t.stop()); message("Aufnahme nicht möglich: "+e.message,"warn"); }
}
if (recordButton()) recordButton().onclick = beginRecording;
$("btn-shot").onclick = async () => {
  const session = adb, token = epoch;
  const current = () => !!session && adb === session && token === epoch && !stopping;
  if (!current()) return;
  try {
    let blob;
    if (mode === "live" && decoder) blob = await decoder.snapshot();
    if (!current()) return;
    if (!blob && canvas && mode === "live") blob = await new Promise((r) => canvas.toBlob(r, "image/png"));
    if (!current()) return;
    if (!blob) blob = await capturePng(session, token);
    if (!current()) return;
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "tetherlume-" + new Date().toISOString().replace(/[:.]/g, "-") + ".png";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    message("Screenshot gespeichert ✓", "ok");
  } catch (e) { if (current()) message("Screenshot fehlgeschlagen: " + e.message, "warn"); }
};
$("text-form").onsubmit = (e) => {
  e.preventDefault();
  const input = $("text-input");
  sendText(input.value);
  input.value = "";
};
let shellRequest = 0;
$("shell-form").onsubmit = async (e) => {
  e.preventDefault();
  const cmd = $("shell-input").value.trim();
  const session = adb;
  if (!cmd || !session || stopping) return;
  const output = $("shell-output");
  const request = ++shellRequest;
  output.textContent = "$ " + cmd + "\n…";
  const out = await shell(cmd);
  if (adb !== session || stopping || request !== shellRequest) return;
  output.textContent = "$ " + cmd + "\n" + (out || tr("(keine Ausgabe)"));
};
document.querySelectorAll("[data-app]").forEach((b) => (b.onclick = () =>
  shell(`monkey -p ${b.dataset.app} -c android.intent.category.LAUNCHER 1`)));
$("full").onclick = async () => {
  try { document.fullscreenElement ? await document.exitFullscreen() : await ui.stage.requestFullscreen(); canvas?.focus(); }
  catch { message("Vollbild nicht möglich.", "warn"); }
};
document.addEventListener("fullscreenchange", () => ($("full").textContent = document.fullscreenElement ? tr("⤡ Vollbild beenden") : tr("⤢ Vollbild")));
ui.quality.onchange = () => { try { localStorage.setItem("tetherlume.quality", ui.quality.value); } catch {} if (mode === "live") $("btn-restart").click(); };
try { const q = localStorage.getItem("tetherlume.quality"); if (q && [...ui.quality.options].some((o) => o.value === q)) ui.quality.value = q; } catch {}

// Diagnostic snapshot excludes raw server logs, device names, serials and file names.
function dashboardValues(state) {
  return [state.stopping ? "Trennt …" : state.connected ? "Verbunden" : state.connecting ? "Verbinde …" : "Nicht verbunden",
    state.connected && !state.stopping ? (state.mode === "live" ? "Live" : state.mode === "fallback" ? "Einzelbilder" : "Kein Bild") : "—",
    state.connected && !state.stopping && state.mode === "live" ? (state.fps || "—") : "—",
    state.recording ? "Aktiv / Abschluss" : "Inaktiv"];
}
function performanceAdvice(state) {
  if (state.stopping || !state.connected) return "offline";
  if (state.mode === "fallback") return "fallback";
  if (state.mode !== "live") return "waiting";
  if (state.health === "quiet") return "quiet";
  if (state.health !== "active") return "waiting";
  if (state.lowSamples >= 5) return state.economy ? "economy" : "lower";
  return "normal";
}
const performanceTips = {
  offline:["USB-Gerät verbinden, um die Bildaktivität zu beurteilen.","Connect a USB device to assess frame activity."],
  fallback:["Einzelbildmodus aktiv. Bei Bedarf Live-Video erneut starten.","Still-image mode active. Retry live video if needed."],
  waiting:["Warte auf aussagekräftige Videoframes.","Waiting for meaningful video frame activity."],
  quiet:["Keine neuen Frames seit mindestens 15 Sekunden. Ein statischer Bildschirm kann normal sein. Bei fehlender Reaktion Bild neu starten.","No new frames for at least 15 seconds. A static screen can be normal. Restart video if unresponsive."],
  lower:["Mehrere niedrige FPS-Messwerte. Falls bewegte Inhalte ruckeln, ein niedrigeres Qualitätsprofil ausprobieren.","Several low FPS readings. If moving content stutters, try a lower quality profile."],
  economy:["Mehrere niedrige FPS-Messwerte im Sparprofil. Bei Ruckeln USB-Kabel, Browserlast und Handy prüfen.","Several low FPS readings in Economy mode. If stuttering occurs, check the USB cable, browser load and phone."],
  normal:["Neue Videoframes werden empfangen. Die tatsächliche Bildrate hängt vom Bildinhalt ab.","New video frames are being received. Actual frame rate depends on screen content."]
};
let performanceSamples = 0, performanceEpoch = -1;
function renderDashboard() {
  if (performanceEpoch !== epoch) { performanceSamples = 0; performanceEpoch = epoch; }
  const fpsMatch = ui.fps.textContent.match(/^(\d+) FPS$/);
  const low = !!adb && !stopping && mode === "live" && frameHealth === "active" && fpsMatch && Number(fpsMatch[1]) < 15;
  performanceSamples = low ? Math.min(5, performanceSamples + 1) : 0;
  const tip = performanceAdvice({connected:!!adb,stopping:!!stopping,mode,health:frameHealth,lowSamples:performanceSamples,economy:ui.quality.value === "800,2000000,30"});
  const advice = document.getElementById("performance-advice");
  if (advice && advice.textContent !== performanceTips[tip][english?1:0]) advice.textContent = performanceTips[tip][english?1:0];
  const values = dashboardValues({stopping:!!stopping,connected:!!adb,connecting,mode,fps:ui.fps.textContent,recording:!!recording});
  for (const [i,id] of ["dash-connection","dash-video","dash-fps","dash-record"].entries()) {
    const el = document.getElementById(id);
    if (el && el.textContent !== tr(values[i])) el.textContent = tr(values[i]);
  }
}
function initDashboard() {
  const panel = document.getElementById("device-dashboard");
  if (!panel) return;
  if (english) {
    panel.lang = "en";
    for (const [id,label] of Object.entries({"performance-title":"Performance advisor","dashboard-title":"USB connection overview","dash-label-connection":"Connection","dash-label-video":"Video mode","dash-label-fps":"Frame rate","dash-label-record":"Recording","dash-note":"Wi-Fi screen sharing opens separately and is not measured here."})) document.getElementById(id).textContent=label;
  }
  let timer;
  function refresh() {
    clearInterval(timer);
    performanceSamples = 0;
    if (!document.hidden) { renderDashboard(); timer=setInterval(renderDashboard,1000); }
  }
  document.addEventListener("visibilitychange",refresh);
  refresh();
}
function diagnosticRows() {
  const available = v => v ? "Verfügbar" : "Nicht verfügbar";
  return [
    ["Sicherer Browserkontext", available(window.isSecureContext)],
    ["USB-Schnittstelle", available(navigator.usb)],
    ["ADB-Bibliotheken", available(manager && L)],
    ["VideoDecoder", available("VideoDecoder" in window)],
    ["Videoaufnahme", available(typeof MediaRecorder !== "undefined" && typeof HTMLCanvasElement.prototype.captureStream === "function")],
    ["ADB-Verbindung", adb && !stopping ? "Verbunden" : "Nicht verbunden"],
    ["Bildmodus", mode === "live" ? "Live" : mode === "fallback" ? "Einzelbilder" : "Kein Bild"],
    ["Bildaktivität", mode !== "live" ? "—" : frameHealth === "active" ? "Neue Frames" : frameHealth === "quiet" ? "Keine neuen Frames seit mindestens 15 s" : frameHealth === "waiting" ? "Warte auf Frames" : "Nicht verfügbar"],
    ["Bildgröße", mode === "live" && canvas?.width && canvas?.height ? canvas.width + " × " + canvas.height : "—"],
    ["Aufnahme", recording ? "Aktiv / Abschluss" : "Inaktiv"],
  ];
}
function diagnosticAdvice(state) {
  if (!state.secure) return "secure";
  if (!state.usb) return "usb";
  if (!state.libraries) return "libraries";
  if (state.stopping) return "stopping";
  if (!state.connected) return "connect";
  if (state.mode === "fallback") return "fallback";
  if (state.mode === "live") return "live";
  return "restart";
}
const diagnosticTips = {
  secure: ["Öffne Tetherlume über HTTPS.", "Open Tetherlume over HTTPS."],
  usb: ["Nutze einen Browser mit WebUSB oder die WLAN-Bildschirmfreigabe.", "Use a browser with WebUSB or Wi-Fi screen sharing."],
  libraries: ["Warte auf die Bibliotheken. Bei einem Ladefehler prüfe die Internetverbindung und lade neu.", "Wait for the libraries. If loading fails, check your internet connection and reload."],
  stopping: ["Die Verbindung wird gerade beendet.", "The connection is being closed."],
  connect: ["Entsperre dein Android, verwende ein USB-Datenkabel und bestätige die Debugging-Abfrage.", "Unlock Android, use a USB data cable and approve the debugging prompt."],
  fallback: ["Einzelbildmodus aktiv. Für Live-Video kannst du Bild neu starten wählen.", "Still-image mode active. Select Restart video to retry live video."],
  live: ["Live-Modus aktiv. Prüfe, ob das Bild tatsächlich aktualisiert wird.", "Live mode active. Check whether the image is actually updating."],
  restart: ["ADB verbunden, aber kein aktiver Bildmodus. Entsperre das Handy und starte das Bild neu.", "ADB connected, but no active video mode. Unlock your phone and restart video."]
};
function currentDiagnosticAdvice() {
  const key = diagnosticAdvice({secure:window.isSecureContext,usb:!!navigator.usb,libraries:!!(manager&&L),stopping:!!stopping,connected:!!adb,mode});
  if (key === "live" && frameHealth === "quiet") return english ? "No new frames for at least 15 seconds. A static screen can be normal; if the phone image does not respond, try Restart video." : "Seit mindestens 15 Sekunden keine neuen Frames. Bei einem statischen Bildschirm kann das normal sein. Reagiert das Bild nicht, wähle Bild neu starten.";
  return diagnosticTips[key][english?1:0];
}
function renderDiagnostics() {
  const list = $("diag-rows");
  if (!list) return;
  let advice = document.getElementById("diag-advice");
  if (!advice) {
    advice = document.createElement("p");
    advice.id = "diag-advice";
    advice.setAttribute("role","status");
    list.before(advice);
  }
  const tip = currentDiagnosticAdvice();
  if (advice.textContent !== tip) advice.textContent = tip;
  advice.lang = english ? "en" : "de";
  const rows = diagnosticRows();
  const signature = JSON.stringify(rows);
  if (list.dataset.signature === signature) return;
  list.dataset.signature = signature;
  list.replaceChildren();
  for (const [label, value] of rows) {
    const dt = document.createElement("dt"), dd = document.createElement("dd");
    dt.textContent = tr(label); dd.textContent = tr(value); list.append(dt,dd);
  }
}
$("diag-refresh")?.addEventListener("click", renderDiagnostics);
let diagnosticTimer;
$("diag-panel")?.addEventListener("toggle", () => {
  clearInterval(diagnosticTimer);
  diagnosticTimer = undefined;
  if ($("diag-panel").open) {
    renderDiagnostics();
    diagnosticTimer = setInterval(() => {
      if ($("diag-panel").open && !document.hidden) renderDiagnostics();
    }, 1000);
  }
});
document.addEventListener("visibilitychange", () => {
  if (!document.hidden && $("diag-panel")?.open) renderDiagnostics();
});
$("diag").onclick = async () => {
  renderDiagnostics();
  const report = ["Tetherlume Web v" + VERSION + " · scrcpy " + SERVER_VERSION, ...diagnosticRows().map(([k,v])=>tr(k)+": "+tr(v))].join("\n");
  try { await navigator.clipboard.writeText(report); $("diag").textContent = tr("✓ Diagnose kopiert"); setTimeout(() => ($("diag").textContent = tr("Diagnose kopieren")), 2500); }
  catch { window.prompt(tr("Diagnose kopieren:"), report); }
};
navigator.usb?.addEventListener("disconnect", (e) => {
  if (device && (device.raw === e.device || device.device === e.device)) { stop(true); message("USB-Kabel getrennt.", "warn"); }
});
window.addEventListener("beforeunload", () => { try { client?.close(); adb?.close(); } catch {} });

enable(false);
initDashboard();
loadLibs();
