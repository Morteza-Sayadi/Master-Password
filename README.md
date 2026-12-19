<div align="center">

# 🔐 Master Password

**Your passwords. Your computer. Your rules.**

A local, encrypted, offline password manager built for people who actually
care about their digital lives. No cloud. No tracking. No compromises.

[![Version](https://img.shields.io/badge/version-1.0.0-8b5cf6?style=for-the-badge)](https://github.com/morteza-sayadi/master-password/releases)
[![Platform](https://img.shields.io/badge/platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)]()
[![Encryption](https://img.shields.io/badge/AES--256--GCM-encrypted-2de2a6?style=for-the-badge&logo=letsencrypt&logoColor=white)]()
[![Offline](https://img.shields.io/badge/100%25-offline-a78bfa?style=for-the-badge)]()

### Made by **Morteza Sayadi**

</div>

---

## ✨ Why Master Password?

Most password managers want your data on their servers. Master Password
doesn't. It doesn't even know you exist.

- 🔒 **Zero cloud. Zero tracking. Zero telemetry.** Your passwords never
  leave your computer — not even once.
- 🛡️ **AES-256-GCM** encryption with **PBKDF2-SHA256** key derivation
  (390,000 iterations).
- 🎨 **Cyber-themed UI** with smooth animations and a live security gauge.
- 🧠 **Smart password strength analysis** — see at a glance what needs work.
- ⚡ **Built-in generator**, update checker, encrypted backups, and master
  password rotation.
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

## 📦 Download

Head to the [**Releases**](https://github.com/morteza-sayadi/master-password/releases)
page and grab:

- **`MasterPassword-Setup.exe`** — Windows installer (recommended)
- **`MasterPassword.exe`** — Portable single executable

No installation of Python. No dependencies. Just download, double-click,
and start.

---

## 🔐 Security

- **Cipher:** AES-256-GCM (authenticated encryption)
- **KDF:** PBKDF2-HMAC-SHA256, 390,000 iterations
- **Salt:** 16 bytes, random per vault
- **Nonce:** 12 bytes, random per encryption
- **Storage:** `%USERPROFILE%\.master_password\vault.json`

> ⚠️ **There is no password recovery.**
> If you forget your master password, your data is permanently
> unrecoverable. That's not a bug — that's the point.

---

## 🧭 How It Works

1. **First launch** — you create a master password. It's used to derive an
   encryption key via PBKDF2. The key never leaves memory.
2. **Every launch after** — you enter your master password. If it's wrong,
   the vault stays locked. If it's right, everything decrypts in memory.
3. **When you close the app** — the key is wiped from memory. Your encrypted
   vault file remains on disk, unreadable without the master password.
4. **Backups** — export the encrypted vault to any path. Import it back on
   another machine using the same master password.

---

## 🔄 Update Checker

Open **Settings → Update Checker** and click **Check for Updates**.
The app will ask GitHub for the latest release tag and tell you if a newer
version is available. If yes, a link to the release page appears — click it
to download the new installer.

---

## 🤝 Feedback

Found a bug? Have an idea? Open an
[**issue**](https://github.com/morteza-sayadi/master-password/issues) — I read
every single one.

---

## 📝 License

**Proprietary — All rights reserved © 2025 Morteza Sayadi.**

This software and its source code are the exclusive property of
Morteza Sayadi. No part of it may be copied, modified, distributed,
reverse-engineered, or used to build derivative works without explicit
written permission.

The application is provided "as is", without warranty of any kind.
Use at your own risk.

---

<div align="center">

**Built with ❤️ by Morteza Sayadi**

⭐ If you like this project, give it a star — it really means a lot.

</div>
