# 🧟 BEAST OF HUMAN

<p align="center">
  <img src="assets/logo.png" alt="BEAST OF HUMAN Logo" width="160">
</p>

<p align="center">
  <img src="assets/banner.png" alt="BEAST OF HUMAN Banner" width="100%">
</p>

**100-Level Open Source Zombie Survival Shooter**
**Play on Phone, Tablet, or PC — Free Forever**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/Platform-Mobile%20%2B%20Desktop-blue)](https://github.com/Rg100152/beast-of-human)
[![Levels](https://img.shields.io/badge/Levels-100-red)](https://github.com/Rg100152/beast-of-human)
[![Open Source](https://img.shields.io/badge/Open%20Source-Yes-brightgreen)](https://github.com/Rg100152/beast-of-human)
[![Live](https://img.shields.io/badge/Live-Play%20Now-orange)](https://rg100152.github.io/beast-of-human/)

---

## 🎮 PLAY NOW

**[▶ Play in Browser](https://rg100152.github.io/beast-of-human/)**

> No download. No signup. No payment. Just play.

---

## 🧟 About the Game

The dead have risen. The last human must survive 100 escalating levels of undead horror across 10 cursed realms. Every level brings a new nightmare — different backgrounds, deadlier beasts, and darker skies.

BEAST OF HUMAN is a **2D side-scrolling survival shooter** built with pure HTML5 Canvas. It runs on **phone, tablet, and PC** without any framework, plugin, or installation.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎯 **100 Levels** | 10 themed realms × 10 levels each |
| 🧟 **6 Zombie Types** | Normal, Fast, Brute, Armored, Ghost, Boss |
| 📱 **Mobile + PC** | Touch D-pad + keyboard both supported |
| 🖼️ **Unique Backgrounds** | Every level has its own horror backdrop |
| 🎨 **Procedural Assets** | Trees, graves, moons generated per level |
| 🔫 **Armor System** | Dual bar — health + armor absorption |
| 💎 **Gem Currency** | Collect drops, unlock rewards |
| 🎵 **Web Audio** | All sounds generated in code — no files |
| ⚡ **60 FPS** | Optimized for mid-range phones |
| 🆓 **MIT Licensed** | Free for all, forever |

---

## 🎮 Controls

### 📱 Mobile (Touch)
| Action | Button |
|--------|--------|
| Move | D-Pad (bottom-left) |
| Jump | D-Pad Up |
| Shoot | Fire button (bottom-right) |
| Pause | Top-right button |

### 💻 Desktop (Keyboard + Mouse)
| Action | Key |
|--------|-----|
| Move | WASD / Arrow keys |
| Jump | W / Arrow Up / Space |
| Shoot | Left mouse (hold = auto-fire) |
| Pause | P / Esc |
| Fullscreen | F |

---

## 🗺️ Level Themes

| Levels | Realm | Atmosphere |
|--------|-------|------------|
| 1-10 | 🌲 **Dead Forest** | Full moon, gravestones, dead trees |
| 11-20 | ⛪ **Haunted Graveyard** | Fog, crosses, half moon |
| 21-30 | 🌑 **Dark Woods** | Dense trees, crescent moon |
| 31-40 | 🩸 **Blood Swamp** | Red sky, blood moon |
| 41-50 | 🏚️ **Ruined Village** | Broken buildings, new moon |
| 51-60 | ❄️ **Frozen Wasteland** | Snow, ice, pale moon |
| 61-70 | 🔥 **Burning City** | Fire, smoke, orange sky |
| 71-80 | ⚰️ **Underground Crypt** | Stone walls, torches |
| 81-90 | 👁️ **Nightmare Realm** | Distorted shapes, purple sky |
| 91-100 | 🌀 **Chaos Dimension** | Glitch effects, multi-moon |

---

## 🚀 Quick Start (Local)

```bash
# Clone the repository
git clone https://github.com/Rg100152/beast-of-human.git
cd beast-of-human

# Download 100 level backgrounds (one-time)
pip install Pillow
python scripts/download_backgrounds.py

# Start local server
python -m http.server 8000

# Open http://localhost:8000 in browser
```

**Or just open `index.html` directly** — the game runs offline.

---

## 🛠️ Tech Stack

- **HTML5 Canvas 2D** — rendering
- **Vanilla JavaScript (ES6+)** — no framework
- **Web Audio API** — sound generation
- **Procedural generation** — seeded RNG for assets
- **Python + Pillow** — background downloader
- **GitHub Pages** — free hosting

---

## 📁 Project Structure

```
beast-of-human/
├── index.html              # game entry point
├── src/
│   ├── data/               # 100 levels + helpers
│   └── utils/              # RNG
├── assets/
│   ├── backgrounds/        # level-001.png ... level-100.png
│   ├── logo.png
│   ├── banner.png
│   └── screenshot.png
├── scripts/
│   └── download_backgrounds.py
├── docs/
│   ├── LEVELS.md
│   └── ASSETS.md
├── README.md
├── LICENSE
└── CONTRIBUTING.md
```

---

## 📸 Gameplay Screenshot

![BEAST OF HUMAN Gameplay](assets/screenshot.png)

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md).

- 🎨 Background images (CC0)
- 🧟 Zombie sprite animations
- 🐛 Bug reports
- 📝 Documentation

---

## 🙏 Credits

### Assets (CC0 — Public Domain)
- Background images — [Topdown Tile 50](https://topdowntile.com), [OpenGameArt](https://opengameart.org), [Kenney](https://kenney.nl)
- Zombie sprites — [OpenGameArt CC0 collection](https://opengameart.org)

### Technology
- **HTML5 Canvas** — W3C standard
- **Web Audio API** — W3C standard
- **Python Pillow** — [github.com/python-pillow/Pillow](https://github.com/python-pillow/Pillow)

### Developer
- **RAJ GAUTAM** — [GitHub](https://github.com/Rg100152)

  Student at Veer Bahadur Singh Purvanchal University, Jaunpur, U.P. Interested in pentesting, exploring tools, and Linux distros.

---

## 📄 License

**MIT License** — Free for everyone, forever.

See [LICENSE](LICENSE) for full text.

You can use, modify, distribute, and even sell this game.
No attribution required (but appreciated).

---

## ❤️ A Note for Open Source Lovers

This game is built with love for everyone who believes that great games should be free, open, and shared. If you are an open source lover, this project is yours too. Fork it, improve it, share it, and keep the spirit of free software alive. Every star, every contribution, and every kind word means the world. Thank you for being part of this journey. 🧟❤️

---

## ⭐ Show Your Support

If you enjoy this game:
- ⭐ **Star** this repository
- 🐛 **Report** bugs
- 🎨 **Contribute** assets
- 📢 **Share** with friends

---

**Made with 🧟 and ❤️ for the open-source community.**