<div align="center">

# Master Password

### Your passwords. Your computer. Your rules.

A local, encrypted, offline password manager built for people who actually care about their digital lives.
No cloud. No tracking. No compromises.

**Created by [Morteza Sayadi](https://github.com/Morteza-Sayadi)** · MIT License · **v1.1.0**

[![Version](https://img.shields.io/badge/version-1.1.0-8b5cf6?style=for-the-badge)](https://github.com/Morteza-Sayadi/Master-Password/releases)
[![Platform](https://img.shields.io/badge/platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)]()
[![Encryption](https://img.shields.io/badge/AES--256--GCM-encrypted-2de2a6?style=for-the-badge&logo=letsencrypt&logoColor=white)]()
[![Offline](https://img.shields.io/badge/100%25-offline-a78bfa?style=for-the-badge)]()
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)

**English** · [فارسی](#-نسخه-فارسی)

</div>

---

## Why Master Password

Most password managers want your data on their servers. Master Password doesn't. It doesn't even know you exist.

| | |
|---|---|
| **Local by design** | Your passwords never leave your computer. No cloud, no sync, no telemetry. |
| **Real cryptography** | AES-256-GCM authenticated encryption with PBKDF2-SHA256 (390,000 iterations). |
| **Zero knowledge** | The app never stores your master password. If you forget it, nobody can recover it. |
| **One file vault** | Everything lives in a single encrypted JSON file. Easy to back up anywhere. |
| **Beautiful interface** | A modern cyber-themed UI with smooth animations and pure SVG icons. |
| **Bilingual** | Full English and Persian support with automatic RTL layout. |

---

## Features

| Feature | Description |
|---|---|
| Local encrypted vault | AES-256-GCM, PBKDF2-SHA256 (390k iterations) |
| Master password | Only one password to remember — ever |
| Add / Edit / Delete | Full credential management |
| Live search | Filter by site, username, or category |
| Password generator | Configurable length, cryptographically random |
| Security score gauge | Circular gauge showing overall vault strength |
| Categories and notes | Organize your credentials your way |
| Copy user / copy pass | Separate one-click buttons |
| Trash with restore | Soft delete — recover any deleted credential |
| Favorites | Star important credentials, filter them in one click |
| Sort and filter | Sort by name, date, or strength |
| Auto-icon detection | Automatic SVG icons based on site |
| Strength meter | Colored bar and label under every card |
| Reveal animation | Cinematic reveal with typewriter effect and 5s countdown |
| Encrypted backups | Export and import vault files |
| Master rotation | Change your master password anytime |
| Update checker | Reads `version.json` for new releases |
| Two languages | English and Persian with RTL support |
| Zero emoji | Clean inline SVG icons everywhere |

---

## Download

Head to the [**Releases**](https://github.com/Morteza-Sayadi/Master-Password/releases) page.

| File | Description |
|---|---|
| **`MasterPassword-Setup.exe`** | Windows installer (recommended) |
| `MasterPassword.exe` | Portable single executable |

**Requirements:** Windows 10 or 11 · [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)

No Python required. No dependencies. Just download, double-click, and start.

---

## First Launch

1. Run the installer
2. Open **Master Password**
3. Create your master password (minimum 6 characters)
4. Start adding credentials

> **There is no password recovery.**
> If you forget your master password, your data is permanently unrecoverable. That's not a bug — that's the point.

---

## Security

| Layer | Implementation |
|---|---|
| **Cipher** | AES-256-GCM (authenticated encryption) |
| **KDF** | PBKDF2-HMAC-SHA256 |
| **Iterations** | 390,000 |
| **Salt** | 16 bytes, random per vault |
| **Nonce** | 12 bytes, random per encryption |
| **Vault file** | `%USERPROFILE%\.master_password\vault.json` |
| **Network** | Zero. Everything stays on your machine. |

Every credential is encrypted before it touches disk. The decryption key exists only in RAM while the vault is unlocked. When you lock the app, the key is wiped.

---

## How It Works

1. **First launch** — you create a master password. It's used to derive an encryption key via PBKDF2. The key never leaves memory.
2. **Every launch after** — you enter your master password. Wrong password, vault stays locked. Right password, everything decrypts in memory.
3. **When you lock** — the key is wiped from memory. The encrypted vault file remains on disk, unreadable without the master password.
4. **Backups** — export the encrypted vault to any path. Import it back on another machine using the same master password.

---

## Update Checker

Open **Settings → Update Checker** and click **Check for Updates**. The app reads `version.json` from this repository and tells you if a newer version is available.

---

## Changelog

### v1.1.0
- Copy username and password separately
- Trash with restore (soft delete)
- Favorites — star and filter important credentials
- Sort and filter controls
- Auto-icon detection using inline SVG
- Password strength meter under every card
- Cinematic password reveal with 5-second countdown
- New About section with version, author, and license
- Removed all emoji — replaced with inline SVG icons

### v1.0.0
- Initial release
- AES-256-GCM + PBKDF2-SHA256
- English and Persian support
- Local encrypted vault
- Password generator
- Update checker via `version.json`
- Encrypted backup export/import
- Master password rotation

---

## Feedback

Found a bug? Have an idea? Open an [issue](https://github.com/Morteza-Sayadi/Master-Password/issues) — I read every single one.

---

## License

**MIT License**

Copyright (c) 2025 Morteza Sayadi

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

---

<div align="center">

**Master Password App By Morteza Sayadi | MIT License**

</div>

---
---

<div dir="rtl">

# Master Password

### رمزهای عبورت. کامپیوتر خودت. قوانین خودت.

یک مدیر رمز عبور محلی، رمزنگاری‌شده و کاملاً آفلاین برای کسانی که واقعاً به زندگی دیجیتال خود اهمیت می‌دهند.
بدون ابر. بدون ردیابی. بدون سازش.

**ساخته‌شده توسط [مرتضی صیادی](https://github.com/Morteza-Sayadi)** · لایسنس MIT · **نسخه ۱.۱.۰**

[English](#master-password) · **فارسی**

---

## چرا Master Password؟

بیشتر مدیرهای رمز عبور می‌خواهند داده‌هایت روی سرورهایشان باشد. Master Password این‌طور نیست. حتی نمی‌داند تو وجود داری.

| | |
|---|---|
| **طراحی محلی** | رمزهای عبور هرگز از کامپیوترت خارج نمی‌شوند. بدون ابر، بدون همگام‌سازی، بدون ردیابی. |
| **رمزنگاری واقعی** | رمزنگاری احراز هویت‌شده AES-256-GCM با مشتق‌سازی کلید PBKDF2-SHA256 (۳۹۰,۰۰۰ تکرار). |
| **بدون دانش صفر** | برنامه هرگز رمز عبور اصلی را ذخیره نمی‌کند. اگر فراموشش کنی، هیچ‌کس نمی‌تواند بازیابی‌اش کند. |
| **یک فایل گاوصندوق** | همه‌چیز در یک فایل JSON رمزنگاری‌شده است. پشتیبان‌گیری از هر جای دیگر آسان است. |
| **رابط کاربری زیبا** | یک رابط مدرن سایبری با انیمیشن‌های نرم و آیکون‌های SVG خالص. |
| **دو زبانه** | پشتیبانی کامل انگلیسی و فارسی با چیدمان خودکار راست‌به‌چپ. |

---

## ویژگی‌ها

| ویژگی | توضیح |
|---|---|
| گاوصندوق محلی رمزنگاری‌شده | AES-256-GCM، PBKDF2-SHA256 (۳۹۰ هزار تکرار) |
| رمز عبور اصلی | فقط یک رمز برای یادآوری — همیشه |
| افزودن / ویرایش / حذف | مدیریت کامل رمزها |
| جستجوی زنده | فیلتر بر اساس نام سایت، نام کاربری یا دسته‌بندی |
| تولیدکننده رمز عبور | طول قابل تنظیم، تصادفی رمزنگاری‌شده |
| نشانگر امتیاز امنیت | نمودار دایره‌ای که قدرت کلی گاوصندوق را نشان می‌دهد |
| دسته‌بندی و یادداشت | رمزهایت را به روش خودت سازمان‌دهی کن |
| کپی نام کاربری / رمز عبور | دکمه‌های جداگانه یک‌کلیکی |
| سطل زباله با بازیابی | حذف نرم — هر رمز حذف‌شده را بازیابی کن |
| علاقه‌مندی‌ها | رمزهای مهم را ستاره‌دار کن، با یک کلیک فیلترشان کن |
| مرتب‌سازی و فیلتر | مرتب‌سازی بر اساس نام، تاریخ یا قدرت |
| تشخیص خودکار آیکون | آیکون‌های SVG خودکار بر اساس سایت |
| نشانگر قدرت رمز | نوار رنگی و برچسب زیر هر کارت |
| انیمیشن نمایش رمز | نمایش سینمایی با افکت تایپ‌رایتر و شمارش معکوس ۵ ثانیه |
| پشتیبان‌گیری رمزنگاری‌شده | خروجی و ورودی فایل‌های گاوصندوق |
| تغییر رمز عبور اصلی | هر زمان که بخواهی |
| بررسی به‌روزرسانی | خواندن `version.json` برای نسخه‌های جدید |
| دو زبانه | انگلیسی و فارسی با پشتیبانی راست‌به‌چپ |
| بدون ایموجی | آیکون‌های SVG تمیز در همه‌جا |

---

## دانلود

به صفحه [**Releases**](https://github.com/Morteza-Sayadi/Master-Password/releases) برو.

| فایل | توضیح |
|---|---|
| **`MasterPassword-Setup.exe`** | نصب‌کننده ویندوز (توصیه‌شده) |
| `MasterPassword.exe` | نسخه پرتابل تک‌فایل |

**پیش‌نیاز:** ویندوز ۱۰ یا ۱۱ · [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)

بدون نیاز به پایتون. بدون وابستگی. فقط دانلود کن، دابل‌کلیک کن و شروع کن.

---

## اولین اجرا

1. نصب‌کننده را اجرا کن
2. برنامه **Master Password** را باز کن
3. رمز عبور اصلی خود را بساز (حداقل ۶ کاراکتر)
4. شروع به ذخیره کردن رمزها کن

> **بازیابی رمز عبور وجود ندارد.**
> اگر رمز عبور اصلی را فراموش کنی، داده‌هایت برای همیشه غیرقابل بازیابی هستند. این یک باگ نیست — این خود هدف است.

---

## امنیت

| لایه | پیاده‌سازی |
|---|---|
| **رمزنگاری** | AES-256-GCM (رمزنگاری احراز هویت‌شده) |
| **مشتق کلید** | PBKDF2-HMAC-SHA256 |
| **تعداد تکرار** | ۳۹۰,۰۰۰ |
| **نمک** | ۱۶ بایت، تصادفی برای هر گاوصندوق |
| **نانس** | ۱۲ بایت، تصادفی برای هر رمزنگاری |
| **فایل گاوصندوق** | `%USERPROFILE%\.master_password\vault.json` |
| **شبکه** | صفر. همه‌چیز روی دستگاه خودت می‌ماند. |

هر رمز قبل از رسیدن به دیسک رمزنگاری می‌شود. کلید رمزگشایی فقط در حافظه موقت (RAM) هنگام باز بودن گاوصندوق وجود دارد. وقتی برنامه را قفل کنی، کلید پاک می‌شود.

---

## چطور کار می‌کند

1. **اولین اجرا** — یک رمز عبور اصلی می‌سازی. از آن برای مشتق‌سازی کلید رمزنگاری با PBKDF2 استفاده می‌شود. کلید هرگز از حافظه خارج نمی‌شود.
2. **هر اجرای بعدی** — رمز عبور اصلی را وارد می‌کنی. رمز اشتباه، گاوصندوق قفل می‌ماند. رمز درست، همه‌چیز در حافظه رمزگشایی می‌شود.
3. **وقتی قفل می‌کنی** — کلید از حافظه پاک می‌شود. فایل رمزنگاری‌شده روی دیسک می‌ماند و بدون رمز عبور اصلی غیرقابل خواندن است.
4. **پشتیبان‌ها** — گاوصندوق رمزنگاری‌شده را به هر مسیری صادر کن. روی دستگاه دیگر با همان رمز عبور اصلی واردش کن.

---

## بررسی به‌روزرسانی

**تنظیمات → بررسی به‌روزرسانی** را باز کن و روی **بررسی به‌روزرسانی** کلیک کن. برنامه فایل `version.json` را از این مخزن می‌خواند و به تو می‌گوید نسخه جدیدتر موجود است یا نه.

---

## تاریخچه تغییرات

### نسخه ۱.۱.۰
- کپی نام کاربری و رمز عبور به‌صورت جداگانه
- سطل زباله با بازیابی (حذف نرم)
- علاقه‌مندی‌ها — ستاره‌دار کردن و فیلتر کردن رمزهای مهم
- کنترل‌های مرتب‌سازی و فیلتر
- تشخیص خودکار آیکون با SVG داخلی
- نشانگر قدرت رمز زیر هر کارت
- نمایش سینمایی رمز با شمارش معکوس ۵ ثانیه
- بخش درباره جدید با نسخه، سازنده و لایسنس
- حذف همه ایموجی‌ها — جایگزینی با آیکون‌های SVG

### نسخه ۱.۰.۰
- انتشار اولیه
- AES-256-GCM + PBKDF2-SHA256
- پشتیبانی انگلیسی و فارسی
- گاوصندوق محلی رمزنگاری‌شده
- تولیدکننده رمز عبور
- بررسی به‌روزرسانی از طریق `version.json`
- خروجی/ورودی پشتیبان رمزنگاری‌شده
- تغییر رمز عبور اصلی

---

## بازخورد

باگی پیدا کردی؟ ایده‌ای داری؟ یک [issue](https://github.com/Morteza-Sayadi/Master-Password/issues) باز کن — همه را می‌خوانم.

---

## لایسنس

**لایسنس MIT**

Copyright (c) 2025 Morteza Sayadi

---

<div align="center">

**Master Password App By Morteza Sayadi | MIT License**

</div>

</div>
