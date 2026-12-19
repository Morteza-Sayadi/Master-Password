<div align="center">

# 🔐 Master Password

**A local, encrypted, offline password manager — built for people who care about their data.**

[![Version](https://img.shields.io/badge/version-1.0.0-8b5cf6?style=for-the-badge)](https://github.com/morteza-sayadi/master-password/releases)
[![Python](https://img.shields.io/badge/python-3.8%2B-2de2a6?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-a78bfa?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)]()
[![Made with](https://img.shields.io/badge/made%20with-❤️%20by%20Morteza%20Sayadi-e11d48?style=for-the-badge)]()

</div>

---

## ✨ Why Master Password?

- 🔒 **Zero cloud. Zero tracking. Zero telemetry.** Your passwords never leave your computer.
- 🛡️ **AES-256-GCM** encryption with **PBKDF2-SHA256** key derivation (390,000 iterations).
- 🎨 **Beautiful cyber-themed UI** with smooth animations and a real security gauge.
- 🧠 **Smart password strength analysis** — see at a glance which passwords need work.
- ⚡ **Built-in generator**, update checker, encrypted backups, and master password rotation.
- 💾 **One file vault** — a single encrypted JSON, easy to back up anywhere.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🔐 Local encrypted vault | AES-256-GCM, PBKDF2-SHA256 (390k rounds) |
| 🎯 Master password | Only one password to remember — ever |
| ➕ CRUD | Add, edit, delete, search credentials |
| 🔍 Live search | Filter by site, user, or category |
| ⚡ Password generator | Configurable length, cryptographically random |
| 📊 Security score | Circular gauge showing overall vault strength |
| 🏷️ Categories & notes | Organize your credentials your way |
| 💾 Encrypted backups | Export / import vault files safely |
| 🔑 Master rotation | Change your master password anytime |
| 🔄 Update checker | Auto-check GitHub releases for new versions |
| 🎨 Animated UI | Smooth, modern, purple-green cyber aesthetic |
| 🔒 Auto-lock | Lock the vault with a single click |

---

## 📸 Screenshots

> Screenshots coming soon — run the app to see it in action.

---

## 📦 Download

Head over to the [**Releases**](https://github.com/morteza-sayadi/master-password/releases) page and grab:

- `MasterPassword-Setup.exe` — Windows installer
- `MasterPassword.exe` — Portable single executable

---

## 🛠️ Build from Source

```bash
# 1. Clone
git clone https://github.com/morteza-sayadi/master-password.git
cd master-password

# 2. Create venv
python -m venv .venv
.venv\Scripts\activate   # Windows

# 3. Install
pip install -r requirements.txt

# 4. Run
python main.py
