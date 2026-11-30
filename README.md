# Surf(Steam Version)

![Platform](https://shields.io)
![Python](https://shields.io)
![Packager](https://shields.io)
![Installer](https://shields.io)
![Offline](https://shields.io)

A standalone, native Windows desktop distribution of Microsoft Edge's hidden **Surf** minigame. Built using an embedded HTTP server via `pywebview`, compiled into self-contained executables (`.exe`) with `PyInstaller`, and packaged with a standard Windows Setup Wizard via `Inno Setup`.

---

## Overview

Running the raw web files of Edge Surf directly via the `file://` protocol triggers browser CORS restrictions that break asset loading and degrade rendering performance. This project resolves those limitations by wrapping the game in a lightweight native desktop container with a local embedded HTTP server, eliminating external browser dependencies while preserving full hardware acceleration and offline functionality.

---

## Features

* **Standalone Executables:** Runs natively on Windows without requiring a web browser, local server setup, or a Python environment.
* **Dynamic Display Toggle:** Seamlessly switch between windowed (`1280x720`) and borderless fullscreen modes at runtime using `Alt + Enter` or `F11` (injected across both top-level documents and nested `iframe` contexts).
* **Standard Windows Installer:** Distributed as a compiled Setup Wizard featuring a license agreement, customizable installation directory, Start Menu/Desktop shortcuts, and Control Panel uninstaller registration.
* **Self-Contained Assets:** All HTML, JavaScript, CSS, sprites, and audio assets are bundled into a single binary.

---

## Screenshots

### Windows Setup Wizard

| Official Inno Setup Installer |
| :---: |
| ![Setup Wizard](docs/setup-wizard.png) |

### Surf 2 (v133 Modern Edition)

| Windowed Mode (`1280x720`) | Borderless Fullscreen (`Alt + Enter`) |
| :---: | :---: |
| ![Surf 2 Windowed](docs/surf2-windowed.png) | ![Surf 2 Fullscreen](docs/surf2-fullscreen.png) |

### Surf Classic (2021 Edition)

| Windowed Mode (`1280x720`) | Borderless Fullscreen (`Alt + Enter`) |
| :---: | :---: |
| ![Surf Classic Windowed](docs/classic-windowed.png) | ![Surf Classic Fullscreen](docs/classic-fullscreen.png) |



---

## Included Editions

This repository maintains two distinct releases of the game:

| Edition | Description | Architecture Notes |
| :--- | :--- | :--- |
| **Surf (2021 Version)** | The original release featuring classic mechanics, assets, and retro UI. | Direct DOM rendering (`index.html`). |
| **Surf 2 (v133)** | The updated release featuring *Time Trial* and *Zig Zag* modes, character selection, achievements, and it's a modern version of the game(2025). | Nested `iframe` architecture (`surf-iframe.html`). |

---

## System Requirements

End users do not need Python or third-party libraries installed.

* **OS:** Windows 10 (64-bit) or Windows 11
* **Runtime:** Microsoft Edge WebView2 *(pre-installed on Windows 11 and updated Windows 10 systems)*
* **Processor:** Dual-Core CPU (x64)
* **Memory:** 2 GB RAM minimum (4 GB recommended)
* **Storage:** 50 MB available disk space
* **Network:** None required (100% offline)

---

## Installation (End Users)

1. Navigate to the **[Releases](../../releases)** page of this repository.
2. Download the installer for your preferred edition (`Surf_Classic_Setup.exe` or `Surf2_Setup.exe`).
3. Run the Setup Wizard and follow the on-screen instructions.
4. Launch **Surf** from the Desktop shortcut or the Windows Start Menu.

---

## Controls

| Action | Input |
| :--- | :--- |
| **Steer / Navigate** | `Arrow Keys` or `W` / `A` / `S` / `D` *(Mouse and Gamepad supported)* |
| **Speed Boost** | `F` or `Right-Click` |
| **Toggle Fullscreen / Windowed** | `Alt + Enter` or `F11` |
| **Exit Application** | `Alt + F4` *(fullscreen)* or window close button *(windowed)* |

---

## Building from Source

To modify the wrapper or compile the executables manually:

### 1. Prerequisites
Ensure Python 3.10+ is installed, then install the required packages:
```bash
python -m pip install pywebview pyinstaller
```

### 2. Compile Binaries
Run the corresponding `PyInstaller` command from the root directory of each edition:

**Surf Classic (2021):**
```bash
python -m PyInstaller --onefile --noconsole --name "Surf" --icon=Icon.ico --add-data "index.html;." --add-data "manifest.json;." --add-data "resources;resources" app.py
```

**Surf 2 (Modern Edition):**
```bash
python -m PyInstaller --onefile --noconsole --name "Surf" --icon=Icon.ico --add-data "index.html;." --add-data "surf-iframe.html;." --add-data "offline.html;." --add-data "offline.json;." --add-data "appmanifest.webmanifest;." --add-data "register-sw.js;." --add-data "sw.js;." --add-data "favicon.png;." --add-data "favicon.svg;." --add-data "icons;icons" --add-data "js;js" app.py
```

The compiled executable will be generated inside the `dist/` directory.

### 3. Build Windows Installer
Open the provided `.iss` script in **Inno Setup Compiler** (v6.0+) and press `F9` (or `Ctrl + F9`) to compile the final Setup executable.

---

## Legal Disclaimer

This is an independent, non-profit preservation and packaging project created for educational and recreational purposes. The original *Surf* source code, gameplay mechanics, and visual assets are the intellectual property of **Microsoft Corporation**. This project is not affiliated with, endorsed, or sponsored by Microsoft.

