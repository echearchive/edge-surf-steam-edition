<div align="center">

<img src="docs/logo.png" alt="Surf Launcher" width="120">

# Edge Surf — Steam Edition

### Surf Launcher `v2.0.0`

**A native Windows launcher that preserves, packages and instruments Microsoft Edge's hidden Surf games — offline-first, themeable, observable, and entirely local.**

[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f)](#legal)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011%20(x64)-0078D6?logo=windows&logoColor=white)](#requirements)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](#building-from-source)
[![UI](https://img.shields.io/badge/UI-pywebview%20%2B%20WebView2-5b5fc7)](#architecture)
[![Languages](https://img.shields.io/badge/languages-ES%20%7C%20EN%20%7C%20PT%20%7C%20FR%20%7C%20JA-blueviolet)](#12-internationalization)
[![Network](https://img.shields.io/badge/network-off%20by%20default-2ea44f)](#data-privacy-and-network)
[![Telemetry](https://img.shields.io/badge/telemetry-none-2ea44f)](#data-privacy-and-network)

<br>

<img src="docs/launcher_default.png" alt="Surf Launcher — Default theme" width="880">

</div>

---

## Table of contents

- [Overview](#overview)
- [Highlights](#highlights)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Architecture](#architecture)
- [Technical deep dive](#technical-deep-dive)
  - [1. UI ⇄ Python bridge](#1-ui--python-bridge)
  - [2. Local HTTP servers and the media allow-list](#2-local-http-servers-and-the-media-allow-list)
  - [3. Game window instrumentation](#3-game-window-instrumentation)
  - [4. Launcher Log](#4-launcher-log)
  - [5. Persistent settings](#5-persistent-settings)
  - [6. Theme engine](#6-theme-engine)
  - [7. Per-installation configuration](#7-per-installation-configuration)
  - [8. Import / export hardening](#8-import--export-hardening)
  - [9. Image editor](#9-image-editor)
  - [10. Screenshots with F2](#10-screenshots-with-f2)
  - [11. Self-restart protocol](#11-self-restart-protocol)
  - [12. Internationalization](#12-internationalization)
- [Configuration reference](#configuration-reference)
- [Python API reference](#python-api-reference)
- [Data, privacy and network](#data-privacy-and-network)
- [Security model](#security-model)
- [Building from source](#building-from-source)
- [Troubleshooting](#troubleshooting)
- [Known limitations](#known-limitations)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Legal](#legal)
- [Acknowledgements](#acknowledgements)

---

## Overview

Microsoft Edge ships a hidden arcade game: **Surf**, reachable through `edge://surf` or the offline error page. It exists in two historical generations — the original 2021 build and the modern *Surf 2* (v133) — and both are tied to the browser that hosts them.

**Surf Launcher** removes that dependency. It packages both generations into a single native application that:

- runs each game in its **own native window** (fullscreen or windowed) instead of a browser tab;
- works **100 % offline**, serving every asset from the local machine;
- **instruments** the games at runtime — console output, errors and failed resource loads stream into a live in-app log;
- layers a complete **launcher experience** on top: installations, themes, a profile, screenshots, five languages and a full settings surface.

It is deliberately small in its dependency footprint: **one runtime dependency** ([`pywebview`](https://pywebview.flowrl.com/)) for the backend and **zero** for the frontend — the entire UI is a single hand-written HTML file with no build step.

### By the numbers

| | |
|---|---|
| UI | 1 file · `launcher.html` · 1,641 lines · vanilla JS/CSS · **0 npm dependencies** |
| Backend | 1 file · `app.py` · 933 lines · standard library + `pywebview` |
| Bridge | **28** methods exposed to the launcher · **3** exposed to a game window |
| Themes | **2** — *Default* (frosted glass) and *Minimalist* (flat) |
| Locales | **5** × **214** strings — ES · EN · PT · FR · JA |
| Settings | **34** persisted keys · schema-validated on load |
| Games | **2** editions — Surf Classic (2021) and Surf 2 (v133) |

---

## Highlights

| Area | Capability |
|---|---|
| **Runtime** | Native windows for both Surf generations · fullscreen/windowed · `Alt+Enter` / `F11` toggle injected into every frame · optional *Always on top*, *Resizable*, custom resolution |
| **Installations** | Any number of named installations per edition, each with its own screen mode, resolution, launcher visibility, sea-color fix, icon and script · duplicate · sort · hide defaults · import / export as JSON |
| **Observability** | **Launcher Log** — real-time console of launcher + game: `console.*`, uncaught errors, unhandled promise rejections, failed resource loads, window lifecycle · level filters · copy / save · optional rotating log files |
| **Personalization** | Two themes · dynamic palette extraction from any image or video background · accent, glass opacity, panel blur, background blur · light / dark / system / auto · custom profile photo and icons with a built-in **crop / rotate / straighten** editor |
| **Capture** | `F2` in-game screenshots · pure-Python PNG pipeline (no Pillow) · in-app gallery with viewer and delete |
| **Internationalization** | 5 languages with a deterministic fallback chain · live switch, no restart |
| **Operations** | Opt-in update check · proxy support · hardware-acceleration switch · native title bar option · one-click **self-restart** with correct process hand-off |
| **Privacy** | No telemetry · no network access unless you ask for an update check · everything stored under `%LOCALAPPDATA%\SurfLauncher` · one-click data wipe |

---

## Screenshots

### The launcher

<table>
  <tr>
    <td align="center" width="50%"><b>Default theme</b><br><sub>Frosted-glass panels over the animated pixel-art background</sub></td>
    <td align="center" width="50%"><b>Minimalist theme</b><br><sub>Flat, compact layout with a persistent sidebar and Play button</sub></td>
  </tr>
  <tr>
    <td><img src="docs/launcher_default.png" alt="Surf Launcher — Default theme"></td>
    <td><img src="docs/launcher_minimalist.png" alt="Surf Launcher — Minimalist theme"></td>
  </tr>
</table>

### Edge Surf 2 (v133)

<table>
  <tr>
    <td align="center" width="50%"><b>Windowed</b><br><sub>Native window (1280 × 720 by default)</sub></td>
    <td align="center" width="50%"><b>Fullscreen</b><br><sub>Mode selection screen</sub></td>
  </tr>
  <tr>
    <td><img src="docs/surf2-windowed.png" alt="Edge Surf 2 — windowed"></td>
    <td><img src="docs/surf2-fullscreen.png" alt="Edge Surf 2 — fullscreen"></td>
  </tr>
</table>

### Surf Classic (2021)

<table>
  <tr>
    <td align="center" width="50%"><b>Windowed</b><br><sub>Gameplay HUD</sub></td>
    <td align="center" width="50%"><b>Fullscreen</b><br><sub>Character selection</sub></td>
  </tr>
  <tr>
    <td><img src="docs/classic-windowed.png" alt="Surf Classic — windowed"></td>
    <td><img src="docs/classic-fullscreen.png" alt="Surf Classic — fullscreen"></td>
  </tr>
</table>

---

## Installation

### Requirements

| Component | Requirement |
|---|---|
| OS | Windows 10 or 11, **x64** (`MinVersion=10.0` in the installer) |
| Web runtime | **Microsoft Edge WebView2 Runtime** — preinstalled on Windows 11 and current Windows 10 builds |
| Disk | Installed size is dominated by the bundled game builds and the Python runtime (`--onedir`) |
| Python | Only when building from source — **3.10 or newer** |

> Windows 7/8 are **not supported**: both WebView2 and the supported Python versions require Windows 10+.

### Install from a release

1. Download **`SurfLauncher_Setup.exe`** from the [Releases](../../releases) page.
2. Run it. It installs per-user by default (no administrator rights) and offers an all-users option.
3. Pick a language for the installer (ES · EN · PT · FR · JA) and finish the wizard.

> The installer and executable are **not code-signed**. Windows SmartScreen may show a *"Windows protected your PC"* dialog on first run; choose **More info → Run anyway**. See [Troubleshooting](#troubleshooting).

### Controls

| Action | Input |
|---|---|
| Steer | Arrow keys · `WASD` · mouse · gamepad |
| Boost | `F` or right-click |
| Toggle fullscreen / windowed | `Alt` + `Enter` or `F11` |
| Screenshot | `F2` *(Settings → Game → Screenshots with F2)* |
| Quit game window | `Alt` + `F4` |
| Close launcher dialogs / editor | `Esc` |

---

## Architecture

### System overview

```mermaid
flowchart LR
  subgraph PROC["SurfLauncher.exe · Python + pywebview (PyInstaller --onedir)"]
    API["app.py<br/>Api class · 28 methods"]
    MEDIA["Media server<br/>127.0.0.1 : ephemeral port"]
    RING[("Log ring buffer<br/>3000 entries")]
  end
  subgraph WV["Microsoft Edge WebView2"]
    UI["launcher.html<br/>UI · themes · i18n · editor"]
    GAME["Game window(s)<br/>v133 or classic"]
  end
  DISK[("LOCALAPPDATA/SurfLauncher<br/>settings · logs · images")]
  UI <-->|"pywebview.api (JSON)"| API
  API -->|"create_window + evaluate_js"| GAME
  GAME -->|"log_juego / captura / toggle_fullscreen"| API
  UI -->|"HTTP GET"| MEDIA
  API --> RING
  API <--> DISK
  MEDIA --> DISK
```

### Components

| Component | File | Responsibility |
|---|---|---|
| Backend | [`app.py`](app.py) | Window creation, JS API, game lifecycle, settings I/O, logging, media server, screenshot capture, update check, self-restart |
| Frontend | [`launcher.html`](launcher.html) | All UI: two themes, i18n, settings generator, installations manager, Launcher Log, image editor |
| Bundled web builds | `classic/`, `v133/` | The original Surf 2021 and Surf v133 web builds, served as-is (the launcher injects its bridge at runtime; the files on disk are not altered) |
| Assets | `assets/` | Icons, news imagery, splash video, optional fonts |
| Installer | [`SurfLauncher.iss`](SurfLauncher.iss) | Inno Setup 6 script producing `SurfLauncher_Setup.exe` |

### Runtime flow: launching a game

```mermaid
sequenceDiagram
  autonumber
  participant UI as launcher.html
  participant PY as app.py · Api.jugar
  participant GW as Game window
  UI->>UI: resolveCfg(installation) merges global and per-installation settings
  UI->>PY: jugar(cfg)
  PY->>PY: validate id and edition, clamp size, check index.html exists
  PY->>GW: create_window(...) and expose toggle_fullscreen, log_juego, captura
  PY-->>UI: ok true
  PY->>GW: evaluate_js(bridge) once the page has loaded
  GW-->>PY: log_juego(level, message), rate limited
  GW-->>PY: captura() when F2 is pressed
  GW-->>PY: closed event
  PY->>UI: estadoJuego(id, false, seconds)
```

### Processes, threads and ports

| Item | Detail |
|---|---|
| Process model | **Single process.** The launcher window and every game window are WebView2 views hosted by the same Python process. |
| pywebview server | `webview.start(http_server=True)` serves the bundled files (`launcher.html`, `classic/`, `v133/`, `assets/`) over HTTP instead of `file://`. |
| Media server | A `ThreadingHTTPServer` bound to `127.0.0.1` on an **ephemeral port** serves user-owned files (backgrounds, avatar, icons, screenshots). |
| Threads | UI calls arrive on pywebview worker threads · one daemon thread per media connection · a short-lived daemon thread per script injection and per screenshot. |
| Shared state | The log buffer and the running-games table are each guarded by a `threading.Lock`. |

---

## Technical deep dive

> Line references and code excerpts below are extracted directly from the **v2.0.0** sources. Line numbers will drift as the files evolve — search by function name.
>
> Identifiers and code comments are in **Spanish** (the maintainer's working language); this document is the English reference for them.

### 1. UI ⇄ Python bridge

The launcher talks to Python exclusively through `window.pywebview.api`. Every call goes through one defensive wrapper, so the UI **degrades gracefully** when the backend is absent (for example when `launcher.html` is opened in a normal browser during development): a missing API or a failing call returns `null` instead of throwing.

<sub>`launcher.html` · [`L899–L902`](launcher.html#L899-L902)</sub>

```javascript
async function call(fn, ...a) {
  try { const A = window.pywebview && window.pywebview.api; if (A && typeof A[fn] === 'function') return await A[fn](...a); } catch (e) {}
  return null;
}
```

Every public method of the `Api` class is wrapped by `@_seguro`, which converts any exception into an `ERROR` entry in the Launcher Log and returns `None` — a bug in one handler can never take the UI down or vanish silently (a `--noconsole` build has no `stdout` to print to).

### 2. Local HTTP servers and the media allow-list

User-owned files (custom backgrounds, avatar, installation icons, screenshots) live under `%LOCALAPPDATA%\SurfLauncher`, which is writable even when the program is installed under `Program Files`. They reach the UI through a purpose-built loopback server rather than `file://`, for two reasons: WebView2 blocks `file://` media from an HTTP origin, and reading pixels from a cross-origin image taints a `<canvas>` — the dynamic theme and the image editor both need untainted reads, which requires CORS headers.

The server is a strict **allow-list**, not a directory server:

<sub>`app.py` · [`L211–L220`](app.py#L211-L220)</sub>

```python
url = urllib.parse.unquote(self.path.split('?')[0])
nombre = os.path.basename(url)
if url.startswith('/shots/'):
    valido, carpeta = bool(_SHOT_RE.match(nombre)), SHOTDIR
else:
    valido, carpeta = nombre.startswith(('_bg_custom', '_avatar', '_icon_', '_edit_')), self.carpeta
p = os.path.join(carpeta, nombre)
if not valido or not os.path.isfile(p):
    self.send_error(404)
    return
```

- Only four filename prefixes are served from the data folder (`_bg_custom`, `_avatar`, `_icon_`, `_edit_`); `settings.json` and log files are never reachable.
- Screenshots are served from a separate path (`/shots/`) and only if the name matches `^surf_[A-Za-z0-9_-]+\.png$`.
- `os.path.basename` neutralises traversal attempts such as `..%2f`.

Video backgrounds loop and seek correctly because the handler implements HTTP **range requests** (`206 Partial Content`, `416` on invalid ranges):

<sub>`app.py` · [`L225–L241`](app.py#L225-L241)</sub>

```python
rng = self.headers.get('Range')
if rng and rng.startswith('bytes='):
    try:
        a, b = rng[6:].split('-', 1)
        if a == '':
            ini = max(0, tam - int(b))
        else:
            ini = int(a)
            if b:
                fin = min(int(b), tam - 1)
        if ini > fin or ini >= tam:
            raise ValueError
        codigo = 206
    except ValueError:
        self.send_response(416)
        self.send_header('Content-Range', 'bytes */%d' % tam)
        self.end_headers()
```

### 3. Game window instrumentation

When a game starts, Python injects a JavaScript **bridge** (`_PUENTE_JS`) into the game page once it has loaded. The bridge:

- wraps `console.log / info / debug / warn / error` and forwards each call to the launcher;
- listens for `error` in the **capture phase** (so failed `<img>`/`<script>` loads are reported with the offending URL) and for `unhandledrejection`;
- polls every 500 ms for nested `<iframe>`s — Surf 2 renders inside one — and hooks each new frame's `window` and `document` as they appear;
- installs the `F11` / `Alt+Enter` fullscreen toggle and the `F2` screenshot key in **every** frame;
- optionally forces a light color scheme to fix the black ocean seen when Windows is in dark mode.

Games can be chatty, so the bridge **rate-limits** itself to 30 messages per second and reports how many it dropped, instead of flooding the UI:

<sub>`app.py` · [`L307–L315`](app.py#L307-L315)</sub>

```javascript
function enviar(l, m){
  var ahora = Date.now();
  if (ahora - ventana > 1000) {
    if (omitidos) { entregar('WARN', '(' + omitidos + ' mensajes omitidos por exceso de salida)'); omitidos = 0; }
    ventana = ahora; enviados = 0;
  }
  if (enviados >= 30) { omitidos++; return; }
  enviados++; entregar(l, m);
}
```

Frame hooking is idempotent (a marker on each `window` prevents double wrapping):

<sub>`app.py` · [`L324–L342`](app.py#L324-L342)</sub>

```javascript
function hook(w, tag){
  try {
    if (w.__surfHooked) return;
    w.__surfHooked = true;
    Object.keys(MAP).forEach(function(n){
      var o = w.console[n]; if (!o) return;
      w.console[n] = function(){
        try { enviar(MAP[n], tag + Array.prototype.map.call(arguments, fmt).join(' ')); } catch(e) {}
        return o.apply(w.console, arguments);
      };
    });
    w.addEventListener('error', function(e){
      var t = e.target;
      if (t && t !== w && (t.src || t.href)) enviar('ERROR', tag + 'No se pudo cargar: ' + (t.src || t.href));
      else enviar('ERROR', tag + (e.message || 'Error') + (e.filename ? ' (' + String(e.filename).split('/').pop() + ':' + e.lineno + ')' : ''));
    }, true);
    w.addEventListener('unhandledrejection', function(e){ enviar('ERROR', tag + 'Promesa rechazada: ' + fmt(e.reason)); });
  } catch(e) {}
}
```

The exposed surface in a game window is intentionally tiny — only `toggle_fullscreen`, `log_juego` and `captura`.

### 4. Launcher Log

The log is a **bounded ring buffer** shared by the launcher, the games and any Python thread. Entries carry a monotonically increasing id, a timestamp, a level and a source (`launcher`, `interfaz`, `python`, or an installation id):

<sub>`app.py` · [`L91–L106`](app.py#L91-L106)</sub>

```python
def log(nivel, msg, fuente='launcher'):
    global _LOG_ID
    nivel = str(nivel).upper()
    if nivel not in _NIVELES:
        nivel = 'INFO'
    marca = time.strftime('%H:%M:%S') + '.%03d' % (int(time.time() * 1000) % 1000)
    with _LOG_LOCK:
        _LOG_ID += 1
        e = {'id': _LOG_ID, 'h': marca, 'n': nivel, 'f': str(fuente), 'm': str(msg)}
        _LOG.append(e)
        if _LOGFILE is not None:
            try:
                _LOGFILE.write(_linea(e) + '\n')
                _LOGFILE.flush()
            except Exception:
                pass
```

Log entries are **never pushed** to the UI. It **polls** with the last id it has seen, so only new entries cross the bridge and the logger never calls into WebView2 from whatever thread happened to emit the message:

<sub>`launcher.html` · [`L1422–L1425`](launcher.html#L1422-L1425)</sub>

```javascript
async function pollLog() {
  try { const r = await call('log_desde', lastId); if (r && r.length) { lastId = r[r.length - 1].id; addLogEntries(r); } } catch (e) {}
  setTimeout(pollLog, 500);
}
```

Design notes:

- **Why polling?** Pushing from arbitrary threads with `evaluate_js` can fail while a window is closing — the only two Python → UI pushes that exist (`estadoJuego` and `capturaNueva`, both lifecycle events) are wrapped in `try/except` for that reason. For the high-volume log stream, a 2 Hz pull is cheap and race-free.
- **Bounded everywhere:** 3000 entries in Python, 1500 DOM nodes in the UI. Game messages are truncated (900 characters in the bridge, 2000 in Python).
- **Safe rendering:** log lines are built with `textContent`, never `innerHTML` — game output cannot inject markup into the launcher.
- **Uncaught errors** in any Python thread are captured through `sys.excepthook` and `threading.excepthook`.
- **Optional file logging:** one file per session (`launcher_YYYYMMDD_HHMMSS.log`), newest 10 kept.

### 5. Persistent settings

Settings live in `%LOCALAPPDATA%\SurfLauncher\settings.json`. Writes are **atomic** — the file is written to a temporary name and swapped in with `os.replace`, so a crash mid-write can never leave a truncated file:

<sub>`app.py` · [`L547–L559`](app.py#L547-L559)</sub>

```python
@_seguro
def guardar_ajustes(self, d):
    if not isinstance(d, dict):
        return False
    texto = json.dumps(d, ensure_ascii=False, indent=1)
    if len(texto) > 2000000:
        log('ERROR', 'Ajustes demasiado grandes (%d bytes); no se guardan' % len(texto))
        return False
    tmp = ARCH_AJUSTES + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(texto)
    os.replace(tmp, ARCH_AJUSTES)
    return True
```

Reading is **defensive**. The loaded JSON is never trusted: each key is accepted only if its type matches the default's, numeric ranges are clamped, colors and filenames are validated against regular expressions, and the two built-in installations are re-created if missing:

<sub>`launcher.html` · [`L942–L968`](launcher.html#L942-L968)</sub>

```javascript
function mergeSaved(saved) {
  const s = clone(DEF);
  if (saved && typeof saved === 'object') {
    for (const k of Object.keys(DEF)) if (k !== 'instances' && saved[k] !== undefined && typeof saved[k] === typeof DEF[k]) s[k] = saved[k];
    if (Array.isArray(saved.instances)) {
      s.instances = [];
      for (const i of saved.instances) {
        if (!i || typeof i.id !== 'string' || !ID_RE.test(i.id) || !['v133', 'classic'].includes(i.ed)) continue;
        const m = mkInst(i.id, String(i.name || i.id).slice(0, 40), i.ed, String(i.icon || 'S').slice(0, 2), i.builtin);
        INST_KEYS.forEach(k => { if (i[k] !== undefined && typeof i[k] === typeof m[k]) m[k] = i[k]; });
        if (m.iconImg && !/^_icon_[\w-]+\.png$/.test(m.iconImg)) m.iconImg = '';
        s.instances.push(m);
      }
    }
  }
  for (const b of DEF.instances.slice().reverse()) if (!s.instances.some(i => i.id === b.id)) s.instances.unshift(clone(b));
  if (!s.instances.some(i => i.id === s.selected)) s.selected = s.instances[0].id;
  if (!Array.isArray(s.names) || !s.names.length) s.names = ['Player'];
  s.activeName = clamp(s.activeName | 0, 0, s.names.length - 1);
  s.glass = clamp(+s.glass || 72, 20, 95); s.panelBlur = clamp(+s.panelBlur, 0, 40) || 0; s.bgBlur = clamp(+s.bgBlur, 0, 22) || 0;
  if (!/^#[0-9a-f]{6}$/i.test(s.accent)) s.accent = THEME_ACCENT[s.theme] || DEF.accent;
  if (!['default', 'minimalist'].includes(s.theme)) s.theme = 'default';
  if (s.bg && (typeof s.bg.file !== 'string' || !/^_bg_custom[\w.]*$/.test(s.bg.file))) s.bg = null;
  if (s.avatar && (typeof s.avatar.file !== 'string' || !/^_avatar[\w.]*$/.test(s.avatar.file))) s.avatar = null;
  if (s.avatar && (typeof s.avatar.src !== 'string' || !/^_avatarsrc_[\w.]*$/.test(s.avatar.src))) s.avatar.src = '';
  return s;
}
```

Two settings are needed **before** the window exists (`nativeTitle` decides `frameless`; `hwAccel` must reach WebView2 through an environment variable), so `app.py` reads the file once at import time. This is why those two require a restart.

### 6. Theme engine

Both themes share a **single DOM**. A `data-theme` attribute on `<body>` switches the entire presentation, and two helper classes show or hide theme-specific elements without touching their original `display` value:

<sub>`launcher.html` · [`L27–L28`](launcher.html#L27-L28)</sub>

```css
body:not([data-theme=minimalist]) .t-min { display: none !important; }
body[data-theme=minimalist] .t-def { display: none !important; }
```

Design tokens are CSS custom properties; the JS side only sets variables and classes:

<sub>`launcher.html` · [`L982–L989`](launcher.html#L982-L989)</sub>

```javascript
function applyAll() {
  const b = document.body, r = document.documentElement.style;
  b.dataset.theme = S.theme; b.classList.toggle('dark-mode', isDark());
  r.setProperty('--accent', S.accent); r.setProperty('--accent-rgb', hexRgb(S.accent));
  r.setProperty('--glass', S.glass / 100); r.setProperty('--blur', S.panelBlur + 'px'); r.setProperty('--bg-blur', S.bgBlur + 'px');
  b.classList.toggle('perf-mode', S.perf); b.classList.toggle('no-console', !S.showConsole); b.classList.toggle('native-title', S.nativeTitle);
  renderBg(); updRestart();
}
```

**Frosted glass** (Default theme) is a gradient fill + `backdrop-filter` + an inset highlight, with a procedurally generated film-grain overlay (an inline SVG `feTurbulence` filter) — no image assets involved. On low-end hardware, *Performance mode* removes every costly effect in one rule:

<sub>`launcher.html` · [`L30–L30`](launcher.html#L30-L30)</sub>

```css
body.perf-mode * { backdrop-filter: none !important; transition: none !important; animation: none !important; }
```

**Dynamic palette.** When you choose a background, the launcher samples it on a 32 × 32 canvas, derives light/dark mode from mean luminance, and picks the most saturated mid-tone pixel as the accent:

<sub>`launcher.html` · [`L997–L1014`](launcher.html#L997-L1014)</sub>

```javascript
function analizar(elm) {
  try {
    const c = document.createElement('canvas'); c.width = 32; c.height = 32;
    const ctx = c.getContext('2d'); ctx.drawImage(elm, 0, 0, 32, 32);
    const data = ctx.getImageData(0, 0, 32, 32).data;
    let lumSum = 0, n = 0, best = -1, R = 219, G = 90, B = 130;
    for (let i = 0; i < data.length; i += 4) {
      const r = data[i], g = data[i + 1], b = data[i + 2], lum = .299 * r + .587 * g + .114 * b;
      lumSum += lum; n++;
      const mx = Math.max(r, g, b), mn = Math.min(r, g, b), sat = mx === 0 ? 0 : (mx - mn) / mx;
      if (sat > best && lum > 35 && lum < 235) { best = sat; R = r; G = g; B = b; }
    }
    const h = n => n.toString(16).padStart(2, '0');
    S.appearance = 'auto'; S.autoDark = (lumSum / n) < 125; S.accent = '#' + h(R) + h(G) + h(B);
    applyAll(); buildSettings(); save();
    uiLog('INFO', 'Tema dinámico: modo ' + (S.autoDark ? 'oscuro' : 'claro') + ', acento ' + S.accent);
  } catch (e) { uiLog('WARN', 'No se pudo analizar el fondo para el tema: ' + e.message); }
}
```

The canvas read only works because the media server sends CORS headers (see §2).

**Typography.** Headings use *New York Medium*, body text *SF Pro Display*, with `Georgia` / `Segoe UI` fallbacks if the optional font files are absent (see [Legal](#legal)).

### 7. Per-installation configuration

An **installation** is a named configuration bound to one edition. Any field can be `inherit`, in which case the global setting applies. The UI resolves the final configuration into a single flat payload; Python never needs to know about inheritance:

<sub>`launcher.html` · [`L1201–L1208`](launcher.html#L1201-L1208)</sub>

```javascript
function resolveCfg(i) {
  return {
    id: i.id, name: i.name, ed: i.ed, screen: i.screen === 'inherit' ? S.gScreen : i.screen, w: i.w || S.gW, h: i.h || S.gH,
    after: i.after === 'inherit' ? S.after : i.after, blue: i.blue === 'inherit' ? S.gBlue : i.blue === 'on',
    top: i.top === 'inherit' ? S.gTop : i.top === 'on', resizable: S.gResizable, bridge: S.gBridge, shots: S.gShots, shotMsg: T('shots_saved'),
    js: [S.gJS, i.js].filter(x => x && x.trim()).join('\n')
  };
}
```

Python then re-validates everything it receives — the UI is not a trust boundary:

<sub>`app.py` · [`L833–L853`](app.py#L833-L853)</sub>

```python
@_seguro
def jugar(self, cfg):
    if not isinstance(cfg, dict):
        log('ERROR', 'Configuración de juego inválida')
        return {'ok': False}
    iid, ed = str(cfg.get('id', '')), cfg.get('ed')
    if ed not in ('v133', 'classic') or not _ID_RE.match(iid):
        log('ERROR', 'Instalación inválida: id=%r edición=%r' % (iid, ed))
        return {'ok': False}
    titulo = (str(cfg.get('name') or '').strip() or ('Surf 2 (v133)' if ed == 'v133' else 'Surf (Classic 2021)'))[:60]
    index = ruta(os.path.join(ed, 'index.html'))
    if not os.path.isfile(index):
        log('ERROR', 'No se encontró %s' % index, iid)
        return {'ok': False}
    with _JUEGOS_LOCK:
        if iid in _JUEGOS:
            log('WARN', '%s ya está en ejecución' % titulo, iid)
            return {'ok': True}
    completa = cfg.get('screen') == 'fullscreen'
    w, h = _num(cfg.get('w'), 1280, 320, 7680), _num(cfg.get('h'), 720, 240, 4320)
    after = cfg.get('after') if cfg.get('after') in ('keep', 'minimize', 'hide') else 'keep'
```

- A repeated *Play* on a running installation is ignored (`_JUEGOS` table).
- `after` controls the launcher window: `keep`, `minimize`, or `hide` — hidden launchers re-appear when the **last** game closes.
- On close, Python reports the session length so the UI can accumulate play time and session count.

### 8. Import / export hardening

Installations can be exported to `surf-installations_YYYYMMDD.json` and imported on another machine. An imported file is **untrusted input**, so every field is re-validated through an allow-list and a clamp, and every import creates *new* installations with fresh ids:

<sub>`launcher.html` · [`L1475–L1484`](launcher.html#L1475-L1484)</sub>

```javascript
function sanitizeImported(x) {
  if (!x || typeof x !== 'object' || !['v133', 'classic'].includes(x.ed)) return null;
  const base = noCtl(x.name).slice(0, 40); if (!base) return null;
  let name = base, n = 2; while (S.instances.some(i => i.name === name)) name = base.slice(0, 34) + ' (' + (n++) + ')';
  let id = newId(); while (getInst(id)) id = newId();
  const m = mkInst(id, name, x.ed, noCtl(x.icon).slice(0, 2), false);
  for (const k of Object.keys(ENUMS)) if (ENUMS[k].includes(x[k])) m[k] = x[k];
  m.w = clamp(parseInt(x.w) || 0, 0, 7680); m.h = clamp(parseInt(x.h) || 0, 0, 4320);
  return m;   // el script personalizado (x.js) NO se importa: un archivo ajeno no debe ejecutar código en tus juegos
}
```

Notably, **custom scripts are never imported.** An installation can carry a JavaScript snippet that runs inside its game window; accepting that from a file would let a stranger's JSON execute code in your games. The launcher counts the skipped scripts and tells you. Limits: file ≤ 1 MiB, ≤ 50 entries read, ≤ 100 installations total.

### 9. Image editor

Profile photos and installation icons share one editor: drag to pan, wheel or slider to zoom (1–6×), rotate in 90° steps, **straighten** from −45° to +45°, flip, reset. The crop mask is a circle for photos and a rounded square for icons.

The hard part is an invariant: **the image must always cover the crop area**, whatever the angle, zoom and pan, or the export would contain transparent corners. The minimum scale depends on the rotation, because a rotated square's bounding box grows by `|cos θ| + |sin θ|`:

<sub>`launcher.html` · [`L1511–L1515`](launcher.html#L1511-L1515)</sub>

```javascript
function edMinScale() {
  const r = ED.D / 2, th = edTheta(), ext = edCircle() ? 2 * r : 2 * r * (Math.abs(Math.cos(th)) + Math.abs(Math.sin(th)));
  return Math.max(ext / ED.iw, ext / ED.ih);
}
const edScale = () => edMinScale() * ED.zoom;
```

Panning is then clamped in the **image's own coordinate frame**. The crop center is mapped back into image space (`R(−θ)·d / s`), constrained to the interval where every crop corner (or the whole circle) lies inside the image, and mapped forward again:

<sub>`launcher.html` · [`L1516–L1533`](launcher.html#L1516-L1533)</sub>

```javascript
function edClamp() {
  if (!ED.img) return;
  const th = edTheta(), s = edScale(), r = ED.D / 2, c = Math.cos(th), sn = Math.sin(th), dx = -ED.px, dy = -ED.py;
  let ux = (c * dx + sn * dy) / s, uy = (-sn * dx + c * dy) / s, minx, maxx, miny, maxy;   // centro del recorte en el marco de la imagen
  if (edCircle()) { maxx = ED.iw / 2 - r / s; maxy = ED.ih / 2 - r / s; minx = -maxx; miny = -maxy; }
  else {
    let mnx = 1e9, mxx = -1e9, mny = 1e9, mxy = -1e9;
    for (const [sx, sy] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
      const ox = (c * sx * r + sn * sy * r) / s, oy = (-sn * sx * r + c * sy * r) / s;
      mnx = Math.min(mnx, ox); mxx = Math.max(mxx, ox); mny = Math.min(mny, oy); mxy = Math.max(mxy, oy);
    }
    minx = -ED.iw / 2 - mnx; maxx = ED.iw / 2 - mxx; miny = -ED.ih / 2 - mny; maxy = ED.ih / 2 - mxy;
  }
  if (minx > maxx) minx = maxx = (minx + maxx) / 2;
  if (miny > maxy) miny = maxy = (miny + maxy) / 2;
  ux = clamp(ux, minx, maxx); uy = clamp(uy, miny, maxy);
  ED.px = -((c * ux - sn * uy) * s); ED.py = -((sn * ux + c * uy) * s);
}
```

The export re-renders the same transform onto an offscreen canvas at 512 × 512 (photo) or 256 × 256 (icon) and sends a PNG data URL to Python:

<sub>`launcher.html` · [`L1567–L1573`](launcher.html#L1567-L1573)</sub>

```javascript
function edExport() {
  const out = edCircle() ? 512 : 256, kk = out / ED.D, cv = document.createElement('canvas'); cv.width = cv.height = out;
  const ctx = cv.getContext('2d'); ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';
  ctx.translate(out / 2 + ED.px * kk, out / 2 + ED.py * kk); ctx.rotate(edTheta()); const s = edScale() * kk; ctx.scale(ED.fx * s, ED.fy * s);
  ctx.drawImage(ED.img, -ED.iw / 2, -ED.ih / 2);
  return cv.toDataURL('image/png');
}
```

Python validates the data URL prefix, decodes strict base64, checks the PNG signature and a 3 MiB cap, never overwrites an existing name, and for photos keeps the **original** next to the crop so it can be re-edited later:

<sub>`app.py` · [`L665–L679`](app.py#L665-L679)</sub>

```python
@_seguro
def guardar_imagen(self, kind, ref, data, src=''):
    """Guarda el PNG ya recortado (data URL). avatar: conserva el original para poder reeditarlo; icon: un archivo por instalación."""
    if kind not in ('avatar', 'icon') or (kind == 'icon' and not _ID_RE.match(str(ref))):
        return {'ok': False, 'error': 'args'}
    data = str(data)
    pref = 'data:image/png;base64,'
    if not data.startswith(pref) or len(data) > 4300000:
        return {'ok': False, 'error': 'data'}
    try:
        png = base64.b64decode(data[len(pref):], validate=True)
    except ValueError:
        return {'ok': False, 'error': 'data'}
    if not png.startswith(b'\x89PNG\r\n\x1a\n') or len(png) > 3 * 1048576:
        return {'ok': False, 'error': 'data'}
```

Flip is applied in the image's frame but chosen from the current 90° parity, so it always mirrors horizontally *as seen on screen*.

### 10. Screenshots with F2

Pressing `F2` in a game calls the exposed `captura()`. The capture is performed on a worker thread so the key press never blocks the game:

1. Resolve the window handle (`window.native.Handle` when available, otherwise `FindWindowW` by title).
2. Switch the thread to **per-monitor DPI awareness** so coordinates are physical pixels under 125 % / 150 % scaling.
3. `BitBlt` the client area from the screen DC with `SRCCOPY | CAPTUREBLT`, then `GetDIBits` into a top-down 32-bit buffer.
4. Convert BGRA → RGB with strided slice assignment (no per-pixel Python loop).
5. Encode a PNG with a ~10-line pure-Python encoder.

<sub>`app.py` · [`L421–L447`](app.py#L421-L447)</sub>

```python
previo = None
try:  # coordenadas físicas aunque Windows use escalado (125 %, 150 %…)
    u32.SetThreadDpiAwarenessContext.restype = vp
    previo = u32.SetThreadDpiAwarenessContext(vp(-4))
except Exception:
    pass
try:
    if u32.IsIconic(hwnd):
        return None
    rc, pt = wintypes.RECT(), wintypes.POINT(0, 0)
    u32.GetClientRect(hwnd, ctypes.byref(rc))
    u32.ClientToScreen(hwnd, ctypes.byref(pt))
    w, h = rc.right - rc.left, rc.bottom - rc.top
    if w <= 0 or h <= 0:
        return None
    hdc = u32.GetDC(None)
    mdc = g32.CreateCompatibleDC(hdc)
    bmp = g32.CreateCompatibleBitmap(hdc, w, h)
    viejo = g32.SelectObject(mdc, bmp)
    try:
        if not g32.BitBlt(mdc, 0, 0, w, h, hdc, pt.x, pt.y, 0x00CC0020 | 0x40000000):  # SRCCOPY | CAPTUREBLT
            return None
        bih = BIH(ctypes.sizeof(BIH), w, -h, 1, 32, 0, 0, 0, 0, 0, 0)
        buf = ctypes.create_string_buffer(w * h * 4)
        if not g32.GetDIBits(mdc, bmp, 0, h, buf, ctypes.byref(bih), 0):
            return None
        return w, h, buf.raw
```

<sub>`app.py` · [`L379–L389`](app.py#L379-L389)</sub>

```python
def _png(w, h, rgb):
    """Codificador PNG mínimo (RGB, 8 bits): evita depender de Pillow."""
    fila, raw = w * 3, bytearray()
    for y in range(h):
        raw.append(0)
        raw += rgb[y * fila:(y + 1) * fila]

    def chunk(tipo, datos):
        return struct.pack('>I', len(datos)) + tipo + datos + struct.pack('>I', zlib.crc32(tipo + datos) & 0xffffffff)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(bytes(raw), 3)) + chunk(b'IEND', b''))
```

Files are written to `%LOCALAPPDATA%\SurfLauncher\screenshots\surf_<installation>_<YYYYMMDD-HHMMSS>.png`; a short toast appears in the game (localized from the launcher's language) and the in-app gallery refreshes.

### 11. Self-restart protocol

Two settings (*Native title bar*, *Hardware acceleration*) only apply at startup. A banner appears when the pending value differs from the one the process booted with, and **Restart now** hands off cleanly:

<sub>`launcher.html` · [`L1442–L1451`](launcher.html#L1442-L1451)</sub>

```javascript
async function reiniciarAhora() {
  const abiertos = Object.keys(running).some(k => running[k]), b = $('restart-btn');
  if (abiertos && !restartArmed) {
    restartArmed = true; b.textContent = T('restart_games');
    setTimeout(() => { restartArmed = false; b.textContent = T('restart_now'); }, 4500); return;
  }
  b.disabled = true; clearTimeout(saveT);
  if (!wiped) await call('guardar_ajustes', S);   // los ajustes nuevos deben estar en disco antes de relanzar
  await call('reiniciar');
}
```

The settings are flushed to disk *first*; then Python spawns a detached copy of itself and closes every window:

<sub>`app.py` · [`L782–L804`](app.py#L782-L804)</sub>

```python
@_seguro
def reiniciar(self):
    args = [sys.executable] if getattr(sys, 'frozen', False) else [sys.executable, os.path.abspath(sys.argv[0])]
    args += ['--wait-pid', str(os.getpid())]
    env = dict(os.environ)
    env['PYINSTALLER_RESET_ENVIRONMENT'] = '1'
    env.pop('_MEIPASS2', None)
    flags = getattr(subprocess, 'DETACHED_PROCESS', 0) | getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)
    log('INFO', 'Reiniciando el launcher')
    subprocess.Popen(args, env=env, close_fds=True, creationflags=flags, cwd=os.path.dirname(os.path.abspath(args[-3])))
    with _JUEGOS_LOCK:
        abiertos = list(_JUEGOS.values())
    for g in abiertos:
        try:
            g.destroy()
        except Exception:
            pass
    _cerrar_log_archivo()
    t = threading.Timer(6, os._exit, args=(0,))  # red de seguridad si algo retiene el cierre
    t.daemon = True
    t.start()
    win.destroy()
    return True
```

The new process must not start WebView2 while the old one still owns the user-data folder — WebView2 refuses two instances with the same folder but different browser arguments (which is exactly what toggling hardware acceleration changes). The child therefore **waits for the parent's PID** before doing anything:

<sub>`app.py` · [`L13–L37`](app.py#L13-L37)</sub>

```python
def _esperar_proceso_anterior(maximo=15):
    """Tras «Reiniciar ahora» el proceso nuevo espera a que termine el anterior: WebView2 no admite dos
    instancias con los mismos datos y distintos argumentos (por ejemplo, al cambiar la aceleración)."""
    if '--wait-pid' not in sys.argv:
        return
    try:
        pid = int(sys.argv[sys.argv.index('--wait-pid') + 1])
    except (ValueError, IndexError):
        return
    if os.name == 'nt':
        import ctypes
        k32 = ctypes.windll.kernel32
        k32.OpenProcess.restype = ctypes.c_void_p
        h = k32.OpenProcess(0x00100000, False, pid)  # SYNCHRONIZE
        if h:
            k32.WaitForSingleObject(ctypes.c_void_p(h), int(maximo * 1000))
            k32.CloseHandle(ctypes.c_void_p(h))
    else:
        fin = time.time() + maximo
        while time.time() < fin:
            try:
                os.kill(pid, 0)
            except OSError:
                break
            time.sleep(0.1)
```

A 6-second watchdog force-exits the old process if something holds the shutdown.

### 12. Internationalization

All UI text lives in one dictionary keyed by string id, with **214** keys in each of five languages. Lookup is a deterministic chain — selected language → English → Spanish → the key itself — so an untranslated string degrades to readable text instead of breaking layout:

<sub>`launcher.html` · [`L916–L921`](launcher.html#L916-L921)</sub>

```javascript
function T(k, soft) {
  let v = L[curLang] && L[curLang][k];
  if (v === undefined) v = L.en[k];
  if (v === undefined) v = L.es[k];
  return v === undefined ? (soft ? '' : k) : v;
}
```

Language switching re-renders the interface in place, with no reload. `System` follows `navigator.language`. Japanese falls back to `Yu Gothic UI` / `Meiryo` for glyphs missing from the Latin fonts.


---

## Configuration reference

### `settings.json`

Location: `%LOCALAPPDATA%\SurfLauncher\settings.json`. All keys are optional — missing or invalid values fall back to the defaults below. *(R)* marks settings that need a [restart](#11-self-restart-protocol).

| Key | Type | Default | Description |
|---|---|---|---|
| `theme` | `"default"` \| `"minimalist"` | `"default"` | Launcher theme |
| `appearance` | `"light"` \| `"dark"` \| `"system"` \| `"auto"` | `"light"` | Color mode. `auto` derives it from the background (see `autoDark`) |
| `autoDark` | boolean | `false` | Result of the last background analysis; used when `appearance` is `auto` |
| `accent` | `#rrggbb` | `#db5a82` | Accent color. Switching theme swaps it for the theme's default *only if you never customized it* (`#3f6212` for Minimalist) |
| `glass` | int `20–95` | `72` | Panel opacity (%) |
| `panelBlur` | int `0–40` | `20` | Backdrop blur of panels (px) |
| `bgBlur` | int `0–22` | `0` | Blur applied to the background video/image (px) |
| `perf` | boolean | `false` | Performance mode — disables blur, transitions and animations |
| `lang` | `"system"` \| `"es"` \| `"en"` \| `"pt"` \| `"fr"` \| `"ja"` | `"system"` | Interface language |
| `after` | `"keep"` \| `"minimize"` \| `"hide"` | `"keep"` | Launcher window behavior when a game starts |
| `splash` | boolean | `true` | Show the startup animation |
| `hideDefaults` | boolean | `false` | Hide the two built-in installations (only effective if you own at least one other) |
| `sort` | `"name"` \| `"recent"` \| `"ed"` | `"name"` | Installation ordering |
| `showConsole` | boolean | `true` | Show the Launcher Log tab |
| `nativeTitle` | boolean | `false` | Use the Windows title bar instead of the custom one **(R)** |
| `hwAccel` | boolean | `true` | GPU rendering; `false` passes `--disable-gpu` to WebView2 **(R)** |
| `logToFile` | boolean | `true` | Write each session to `logs/` (newest 10 kept) |
| `bg` | `null` \| `{type, file}` | `null` | Custom background (`type`: `"video"` \| `"image"`) |
| `avatar` | `null` \| `{file, src}` | `null` | Profile photo: cropped PNG and the preserved original |
| `names` | string[] | `["Player"]` | Offline player names (3–16 chars, `\w`) |
| `activeName` | int | `0` | Index into `names` |
| `gScreen` | `"fullscreen"` \| `"windowed"` | `"fullscreen"` | Default screen mode |
| `gW`, `gH` | int | `1280`, `720` | Default windowed size (UI accepts 320–7680; the backend clamps height to 240–4320) |
| `gBlue` | boolean | `true` | Force a light color scheme in Surf 2 (fixes the black ocean in Windows dark mode) |
| `gTop` | boolean | `false` | Game window always on top |
| `gResizable` | boolean | `true` | Game window resizable |
| `gBridge` | boolean | `true` | Forward the game's console to the Launcher Log |
| `gShots` | boolean | `true` | Enable `F2` screenshots |
| `gJS` | string | `""` | Global script run in every game window (**advanced**; the combined global + installation script is truncated to 20 000 characters by the backend) |
| `proxy` | string | `""` | `http(s)://host:port`, used only by the update check |
| `checkStart` | boolean | `false` | Check for updates at startup (off → the launcher never touches the network on its own) |
| `instances` | object[] | built-ins | See below |
| `selected` | string | `"v133"` | Id of the selected installation |

### Installation object

| Field | Type | Description |
|---|---|---|
| `id` | `[A-Za-z0-9_-]{1,40}` | Stable identifier. Built-ins: `v133`, `classic` |
| `name` | string ≤ 40 | Display name (locked for built-ins) |
| `ed` | `"v133"` \| `"classic"` | Edition |
| `icon` | string ≤ 2 | Letters shown when no image is set |
| `iconImg` | `_icon_<id>_<ms>.png` \| `""` | Custom icon file (takes priority over `icon`) |
| `builtin` | boolean | Built-ins cannot be deleted or renamed |
| `screen` | `inherit` \| `fullscreen` \| `windowed` | Screen mode |
| `w`, `h` | int | Windowed size; `0` inherits `gW` / `gH` |
| `after` | `inherit` \| `keep` \| `minimize` \| `hide` | Launcher behavior |
| `blue`, `top` | `inherit` \| `on` \| `off` | Per-installation overrides of `gBlue` / `gTop` |
| `js` | string | Script run in this installation's game window |
| `last`, `time`, `sessions` | int | Last played (ms epoch), total seconds, session count |

<details>
<summary><b>Example <code>settings.json</code></b> (abridged)</summary>

```json
{
  "theme": "minimalist",
  "appearance": "dark",
  "accent": "#3f6212",
  "lang": "en",
  "gScreen": "windowed",
  "gW": 1280,
  "gH": 720,
  "gShots": true,
  "instances": [
    { "id": "v133", "name": "Surf 2 (v133)", "ed": "v133", "builtin": true,
      "screen": "inherit", "after": "inherit", "iconImg": "", "time": 5400, "sessions": 12 },
    { "id": "c1k9x2ab", "name": "Low-res run", "ed": "v133", "builtin": false,
      "screen": "windowed", "w": 960, "h": 540, "after": "hide", "top": "on" }
  ],
  "selected": "c1k9x2ab"
}
```

</details>

### Command-line arguments

| Argument | Description |
|---|---|
| `--wait-pid <pid>` | **Internal.** Used by the self-restart protocol: delay startup until process `<pid>` has exited (15 s cap). |

### Environment

| Variable | Direction | Purpose |
|---|---|---|
| `LOCALAPPDATA` | read | Location of the data folder (falls back to the home directory, then the temp directory) |
| `WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS` | **set** to `--disable-gpu` | Applied before WebView2 starts when `hwAccel` is `false` |
| `PYINSTALLER_RESET_ENVIRONMENT` | **set** to `1` for the restarted child | Prevents the restarted frozen executable from inheriting the parent's bootloader state |

---

## Python API reference

The launcher page may call the methods below via `pywebview.api.<name>(...)`. Names are Spanish for historical reasons; behavior is documented here.

| Group | Method | Description |
|---|---|---|
| Window & shell | `minimizar()` | Minimize the launcher window |
| Window & shell | `maximizar()` | Toggle fullscreen on the launcher window |
| Window & shell | `cerrar()` | Close the launcher |
| Window & shell | `abrir_url(u)` | Open a URL in the default browser — **`http(s)` only** |
| Window & shell | `abrir_datos()` | Open the program folder in Explorer |
| Window & shell | `abrir_carpeta(clave)` | Open the `datos`, `logs` or `shots` folder |
| Settings & data | `info()` | Version, media-server port, data/log paths, frozen and native-title flags |
| Settings & data | `cargar_ajustes()` | Read `settings.json` (or `{}`) |
| Settings & data | `guardar_ajustes(d)` | Atomically write settings (2 MB cap, must be an object) |
| Settings & data | `set_log_file(activo)` | Start or stop session file logging |
| Settings & data | `borrar_datos()` | Delete settings, background, photo, icons and editor temporaries |
| Launcher Log | `log_desde(ultimo)` | Entries with `id` greater than the one supplied |
| Launcher Log | `log_limpiar()` | Empty the ring buffer |
| Launcher Log | `log_ui(nivel, msg)` | Append a UI-originated entry (source `interfaz`) |
| Launcher Log | `guardar_log()` | Save the whole log through a *Save* dialog |
| Images | `elegir_fondo()` | Pick a background (png/jpg/webp/mp4/webm); copied into the data folder |
| Images | `quitar_fondo()` | Remove the custom background |
| Images | `quitar_avatar()` | Remove the profile photo (crop and original) |
| Images | `elegir_imagen()` | Pick an image (png/jpg/webp, ≤ 12 MB) into an editor temporary |
| Images | `guardar_imagen(kind, ref, data, src)` | Store a cropped PNG as the avatar or a per-installation icon |
| Images | `descartar_imagen(f)` | Delete an icon or editor temporary — validated names only |
| Screenshots | `listar_capturas()` | The 60 newest captures |
| Screenshots | `borrar_captura(f)` | Delete one capture — validated names only |
| Installations | `exportar_instalaciones(data)` | Save installations as JSON through a *Save* dialog |
| Installations | `importar_instalaciones()` | Open and structurally validate a JSON file (≤ 1 MiB, ≤ 50 entries) |
| Updates | `check_updates(proxy)` | Query the latest GitHub release (8 s timeout, optional proxy) |
| Game | `jugar(cfg)` | Validate a config payload and open a game window |
| App | `reiniciar()` | Spawn a detached copy of the launcher and exit |

**Exposed to each game window** (a deliberately smaller surface):

| Function | Description |
|---|---|
| `toggle_fullscreen()` | Toggle fullscreen / windowed |
| `log_juego(level, message)` | Append an entry to the Launcher Log, tagged with the installation id |
| `captura()` | Take a screenshot (`F2`) |

---

## Data, privacy and network

**Surf Launcher collects nothing and sends nothing.** There is no analytics, crash reporting or account system.

### What is stored, and where

Everything lives under `%LOCALAPPDATA%\SurfLauncher\` (Settings → Privacy & data shows the exact paths):

| Path | Contents | Removed by *Delete my data* |
|---|---|:---:|
| `settings.json` | All settings and installations | ✅ |
| `_bg_custom_<ts>.<ext>` | Custom background | ✅ |
| `_avatar_<ts>.png`, `_avatarsrc_<ts>.<ext>` | Profile photo (crop and original) | ✅ |
| `_icon_<id>_<ts>.png` | Installation icons | ✅ |
| `_edit_<ts>.<ext>` | Image-editor temporaries (also purged at every startup) | ✅ |
| `logs/launcher_<ts>.log` | Session logs, newest 10 | ❌ |
| `screenshots/surf_<id>_<ts>.png` | Your `F2` captures | ❌ — they are your images |

### Network

The launcher is **offline by default**. The only outbound request in the code base is the update check, and it runs **only** when you press *Check now* — or at startup if you enable `checkStart`:

```
GET https://api.github.com/repos/echearchive/edge-surf-steam-edition/releases/latest
User-Agent: SurfLauncher/2.0.0
Timeout: 8 s · optional http(s) proxy · no cookies · no identifiers
```

A `404` (no release published yet) is reported as *"No releases published yet"*, not as an error. Links such as *GitHub* open in your default browser, and only `http://` / `https://` URLs are accepted.

---

## Security model

The launcher renders local, trusted HTML but also **executes third-party game code** and **reads user-supplied files**, so the boundaries are explicit.

| Surface | Threat | Mitigation |
|---|---|---|
| Media server | Path traversal, reading arbitrary files | Loopback bind · filename-prefix allow-list · screenshots restricted to a strict regex · `basename` normalization · no directory listing |
| `Api` methods | Malformed or hostile arguments | Each method re-validates its inputs: id regex, edition allow-list, numeric clamps, enum checks, data-URL prefix + strict base64 + PNG signature + size caps |
| File deletion | Deleting outside the data folder | `descartar_imagen` and `borrar_captura` accept only names matching fixed regexes; there is no "delete path" API |
| External URLs | `file://`, `javascript:` | `abrir_url` accepts only `http(s)://` |
| Settings file | Corrupt or tampered JSON | Type-checked, range-clamped, regex-validated on load (§5); atomic writes |
| Imported installations | Code execution via a shared file | Allow-listed fields, new ids, **scripts dropped**, size and count caps (§8) |
| Game console output | Markup injection into the launcher | Rendered with `textContent` only |
| Game window privileges | A game calling launcher functions | Only `toggle_fullscreen`, `log_juego`, `captura` are exposed to it |
| Restart | Frozen child inheriting stale bootloader state | `PYINSTALLER_RESET_ENVIRONMENT=1`, `_MEIPASS2` removed; the child waits for the parent PID |

### Deliberate trade-offs

- **CORS is open (`*`) on the loopback media server.** It is required for canvas sampling. The reachable set is limited to files *you* chose or captured, there is no listing, and the port is ephemeral — but screenshot names embed a timestamp, so treat captures as *locally accessible* to any process that can reach `127.0.0.1`.
- **Custom scripts are code execution by design** — in *your* game windows, written by *you*. They are never imported from files.
- **Binaries are unsigned.** Expect SmartScreen prompts and verify downloads come from this repository's Releases page.

> Found a vulnerability? Please open a private security advisory on GitHub (*Security → Report a vulnerability*) rather than a public issue.

---

## Building from source

### Prerequisites

- Windows 10/11 x64
- Python **3.10+**
- `pip install pywebview pyinstaller`
- [Inno Setup 6](https://jrsoftware.org/isinfo.php) *(only to build the installer)*

### Run in development

```bash
python app.py
```

This runs from source with no packaging step. Any Python exception, JavaScript error or failed resource load appears in the **Launcher Log** tab.

### Package with PyInstaller

```bash
python -m PyInstaller --onedir --noconsole --name "SurfLauncher" --icon=Icon.ico ^
  --add-data "launcher.html;." --add-data "fondo.mp4;." --add-data "assets;assets" ^
  --add-data "classic;classic" --add-data "v133;v133" app.py
```

| Flag | Why |
|---|---|
| `--onedir` | Produces `dist\SurfLauncher\SurfLauncher.exe` plus `_internal\`. Unlike `--onefile`, it has **no self-extracting bootloader** — v1.0.0's `--onefile` builds triggered heuristic antivirus detections, and `--onedir` also starts faster. Unsigned binaries can still be flagged by some engines. |
| `--noconsole` | GUI application. Note `sys.stdout` is `None` in this mode, which is why all diagnostics go through the in-app log. |
| `--icon` | Executable icon. |
| `--add-data "src;dst"` | Bundles the UI, background video, assets and both game builds (`;` is the Windows separator). |

### Build the installer

1. Make sure `dist\SurfLauncher\` exists from the previous step.
2. Open [`SurfLauncher.iss`](SurfLauncher.iss) in Inno Setup and press **Compile** (`Ctrl+F9`).
3. The installer is written to `installer\SurfLauncher_Setup.exe`.

Installer highlights: per-user install by default with an all-users option, x64-only, Windows 10+, LZMA2 ultra compression, five languages, and a stable `AppId` so upgrades replace the previous install.

### Project layout

```text
SurfLauncher/
├── app.py                  # backend: pywebview API, servers, logging, capture
├── launcher.html           # frontend: single-file UI, no build step
├── fondo.mp4               # default animated background
├── Icon.ico                # application icon
├── EULA.txt                # end-user license shown by the installer
├── SurfLauncher.iss        # Inno Setup script
├── assets/
│   ├── Icon.ico  log.ico  UI.png  S1.png  S2.png
│   ├── news_surf.jpg  splash.mp4
│   └── fonts/              # optional; see Legal
├── classic/                # Surf (2021) web build
├── v133/                   # Surf 2 (v133) web build
└── docs/                   # README images
```

### Developing the UI in a browser

`launcher.html` also runs in a normal Chromium window: every backend call goes through the defensive wrapper in §1, so without `pywebview` the UI simply loads defaults. That makes layout and theme work fast. Features that need Python (file dialogs, launching games, persistence) are inert in that mode.

---

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Blank window at startup | WebView2 Runtime missing | Install the *Evergreen* runtime from Microsoft |
| SmartScreen warning | Unsigned installer / executable | **More info → Run anyway** (only from this repository's Releases) |
| Ocean looks black in Surf 2 | Windows is in dark mode | Settings → Game → *Force cyan ocean in Surf 2* |
| `F2` produces nothing | Screenshots disabled, or window minimized | Enable *Screenshots with F2*; keep the game window visible. Check Launcher Log for `No se pudo capturar la ventana` |
| `F2` image is black or offset | GPU / scaling edge case in the screen-copy capture | Worth trying: Settings → Launcher → *Hardware acceleration* off (restart). If it persists, attach the Launcher Log to an issue |
| Settings don't apply after toggling *Native title bar* / *Hardware acceleration* | They only take effect at startup | Press **Restart now** in the banner |
| Custom background video doesn't play | Codec not supported by WebView2 | Re-encode as H.264 `.mp4` or VP9 `.webm` |
| Something is wrong and the cause isn't obvious | — | Open **Launcher Log**; *Save* exports it, or grab `%LOCALAPPDATA%\SurfLauncher\logs\` |
| Want a clean slate | — | Settings → Privacy & data → **Delete my data**, then restart |

---

## Known limitations

- **Screenshots are Windows-only** and copy the pixels visible on screen: a minimized window yields nothing, and an obscured one would capture what is above it.
- **Fonts:** *SF Pro Display* / *New York* are optional; without them the UI falls back to `Segoe UI` / `Georgia`. Only a Regular weight is provided, so bold is browser-synthesized.
- **Translations:** Spanish and English are the reference locales. Portuguese, French and Japanese strings have not been reviewed by native speakers — corrections are welcome.
- **No in-app updater.** The launcher can *check* for a newer release, not install it.
- **Unsigned binaries** (see [Security model](#security-model)).
- **Windows 10+ x64 only.** No Windows 7/8, no 32-bit build, and ARM64 is untested.

---

## Roadmap

Candidates under consideration (no commitments):

- [ ] Automated test suite and CI (backend with a stubbed `webview`, UI with a headless browser)
- [ ] Code-signed installer
- [ ] In-app update download and verification
- [ ] Native-speaker review of PT / FR / JA

---

## Contributing

Contributions are welcome — bug reports with a Launcher Log attached are especially valuable.

**Principles**

- Keep the backend on the **standard library + `pywebview`**. Avoid new runtime dependencies.
- Keep the UI **single-file and build-free**.
- **No network calls** without an explicit, opt-in user action.
- Treat every value crossing the bridge as untrusted and validate it on the Python side.
- New UI text goes into **all five locales**. A quick parity check, with `launcher.html` open in a browser console:

```js
['es','pt','fr','ja'].forEach(l =>
  console.log(l, Object.keys(L.en).filter(k => !(k in L[l]))))   // each list should be empty
```

**Workflow**

1. Fork and branch from `main`.
2. Run `python app.py` and exercise the change; confirm the Launcher Log is free of new errors.
3. Open a pull request describing *what* and *why*, with screenshots for UI changes. [Conventional Commits](https://www.conventionalcommits.org/) are appreciated.

**Reporting a bug** — include: Windows version, launcher version, the installation's edition, steps to reproduce, and the Launcher Log (*Launcher Log → Save*).

---

## Legal

**Edge Surf — Steam Edition is an independent, unofficial community project. It is not affiliated with, endorsed by, or sponsored by Microsoft Corporation.**

| Component | License / owner |
|---|---|
| Launcher code (`app.py`, `launcher.html`, `SurfLauncher.iss`) | [MIT License](LICENSE) |
| Microsoft Edge Surf games (`classic/`, `v133/`) | © Microsoft Corporation — original web builds, bundled as received for preservation and local use, and **not** covered by the MIT license |
| Game artwork, promotional imagery and video used in the UI | Property of their respective owners (including Microsoft); used for identification and illustration, **not** covered by the MIT license |
| SF Pro Display, New York (optional fonts) | © Apple Inc. They are **not** part of the MIT-licensed code and are **not** redistributed by this project; if you use them, do so within Apple's license terms |
| `pywebview` | BSD-3-Clause |
| PyInstaller | GPLv2 with a bootloader exception permitting use in non-GPL applications |
| Inno Setup | Inno Setup License |

*Microsoft*, *Edge*, *Windows* and *WebView2* are trademarks of Microsoft Corporation. *SF Pro* and *New York* are trademarks of Apple Inc. All other trademarks belong to their owners.

If you are a rights holder and have a concern about any content in this repository, please open an issue or contact the maintainer so it can be addressed promptly.

---

## Acknowledgements

- [pywebview](https://pywebview.flowrl.com/) — the cross-platform webview wrapper this launcher is built on
- [Microsoft Edge WebView2](https://developer.microsoft.com/microsoft-edge/webview2/) — the rendering engine
- [PyInstaller](https://pyinstaller.org/) and [Inno Setup](https://jrsoftware.org/isinfo.php) — packaging and installation
- The Microsoft Edge team for creating **Surf**
- Visual layout inspiration: **Horizon Launcher** (Default theme) and **SKLauncher** (Minimalist theme). This project reuses **no code or assets** from either.

<div align="center">

<sub>Surf Launcher v2.0.0 · built with care for a game too good to stay hidden behind a URL.</sub>

</div>
