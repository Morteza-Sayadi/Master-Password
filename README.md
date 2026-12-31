<div align="center">

# Master Password

### Your passwords. Your computer. Your rules.

A local, encrypted, offline password manager built for people who actually care about their digital lives.
No cloud. No tracking. No compromises.

**Created by [Morteza Sayadi](https://github.com/Morteza-Sayadi)** · MIT License · **v1.1.1 (Final)**

[![Version](https://img.shields.io/badge/version-1.1.1-8b5cf6?style=for-the-badge)](https://github.com/Morteza-Sayadi/Master-Password/releases)
[![Status](https://img.shields.io/badge/status-complete-2de2a6?style=for-the-badge)]()
[![Platform](https://img.shields.io/badge/platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)]()
[![Encryption](https://img.shields.io/badge/AES--256--GCM-encrypted-a78bfa?style=for-the-badge&logo=letsencrypt&logoColor=white)]()
[![Offline](https://img.shields.io/badge/100%25-offline-06b6d4?style=for-the-badge)]()
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)

**English** · [فارسی](#-نسخه-فارسی)

</div>

---

## Project Complete

Master Password is **finished**. Every feature a password manager needs is here — and nothing it doesn't.

| What it does | How it does it |
|---|---|
| Stores your passwords | Locally, encrypted with AES-256-GCM |
| Protects them | PBKDF2-SHA256, 390,000 iterations |
| Recovers them | 24-character recovery code |
| Updates itself | One-click download and install |
| Speaks your language | English and Persian, with RTL |
| Stays yours | Zero cloud, zero tracking, zero telemetry |

No roadmap. No "coming soon". This is it.

---

## Why Master Password

Most password managers want your data on their servers. Master Password doesn't. It doesn't even know you exist.

| | |
|---|---|
| **Local by design** | Your passwords never leave your computer. No cloud, no sync, no telemetry. |
| **Real cryptography** | AES-256-GCM authenticated encryption with PBKDF2-SHA256 (390,000 iterations). |
| **Recovery code** | A 24-character recovery code lets you recover if you forget your master password. |
| **One file vault** | Everything lives in a single encrypted JSON file. Easy to back up anywhere. |
| **Auto update** | Built-in update checker with one-click download and install. |
| **Bilingual** | Full English and Persian support with automatic RTL layout. |

---

## Features

| Feature | Description |
|---|---|
| Local encrypted vault | AES-256-GCM, PBKDF2-SHA256 (390k iterations) |
| Master password | Only one password to remember — ever |
| Recovery code | 24-character code in a separate `recovery.json` file |
| Add / Edit / Delete | Full credential management |
| URL + Open Site | Store a URL and open it in one click |
| Live search | Search by site, user, category, or URL |
| Duplicate detection | Warns when a password is already used |
| Password generator | Configurable length, cryptographically random |
| Security score gauge | Circular gauge showing overall vault strength |
| Categories and notes | Organize your credentials your way |
| Copy user / copy pass | Separate one-click buttons |
| Trash with restore | Soft delete — recover any deleted credential |
| Favorites | Star important credentials, filter them in one click |
| Sort and filter | Sort by name, date, last modified, or strength |
| Auto-icon detection | Automatic SVG icons based on site |
| Strength meter | Colored bar and label under every card |
| Last modified | Shows when each credential was last changed |
| Reveal animation | Cinematic reveal with typewriter effect and 5s countdown |
| Encrypted backups | Export and import vault files |
| Master rotation | Change your master password anytime |
| Auto update | Download and install new versions from inside the app |
| Update checker | Reads `version.json` for new releases |
| Two languages | English and Persian with RTL support |
| Zero emoji | Clean inline SVG icons everywhere |

---

## Download

| File | Description |
|---|---|
| **[MasterPassword-Setup.exe](https://github.com/Morteza-Sayadi/Master-Password/releases/download/Release_v1.1.1/MasterPassword-Setup.exe)** | Windows installer (recommended) |
| `MasterPassword.zip` | Portable folder with `_internal` |

**Requirements:** Windows 10 or 11 · [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)

No Python required. No dependencies. Just download, double-click, and start.

---

## First Launch

1. Run the installer
2. Open **Master Password**
3. Create your master password (minimum 6 characters)
4. Save your **Recovery Code** — it's the only way to recover
5. Start adding credentials

> **No password recovery without the code.**
> If you lose both your master password and the recovery code, your data is permanently unrecoverable. That's not a bug — that's the point.

---

## Recovery

A 24-character recovery code is generated on setup and stored in a separate file at `%USERPROFILE%\.master_password\recovery.json`.

If you forget your master password:

1. Click **Forgot password?** on the login screen
2. Enter your recovery code
3. Set a new master password
4. Save the new recovery code

---

## Auto Update

Open **Settings → Update Checker → Check for Updates**. If a new version is available, click **Download & Install Update**. The app downloads the installer, launches it silently, and closes.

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
| **Recovery file** | `%USERPROFILE%\.master_password\recovery.json` |
| **Network** | Zero (except optional update check) |

Every credential is encrypted before it touches disk. The decryption key exists only in RAM while the vault is unlocked. When you lock the app, the key is wiped.

---

## How It Works

1. **First launch** — you create a master password. It's used to derive an encryption key via PBKDF2. The key never leaves memory.
2. **Every launch after** — you enter your master password. Wrong password, vault stays locked. Right password, everything decrypts in memory.
3. **When you lock** — the key is wiped from memory. The encrypted vault file remains on disk, unreadable without the master password.
4. **Backups** — export the encrypted vault to any path. Import it back on another machine using the same master password.

---

## Changelog

### v1.1.1 (Final)
- URL field + Open Site button
- Duplicate password detection with "Save Anyway"
- Last modified timestamp and sort option
- Better search bar with clear button and URL search
- Recovery code in a separate `recovery.json` file
- Auto update: download and install from inside the app
- `_internal` packaging for faster startup and fewer antivirus issues
- Fixed Show/Edit button labels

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

## What's Next

Nothing. Master Password is complete.

The only future work is a mobile version (BeeWare) — but that's a separate project, not an update to this one.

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

**Project complete.**

</div>

---
---

<div dir="rtl">

# Master Password

### رمزهای عبورت. کامپیوتر خودت. قوانین خودت.

یک مدیر رمز عبور محلی، رمزنگاری‌شده و کاملاً آفلاین برای کسانی که واقعاً به زندگی دیجیتال خود اهمیت می‌دهند.
بدون ابر. بدون ردیابی. بدون سازش.

**ساخته‌شده توسط [مرتضی صیادی](https://github.com/Morteza-Sayadi)** · لایسنس MIT · **نسخه ۱.۱.۱ (نهایی)**

[English](#master-password) · **فارسی**

---

## پروژه تمام شد

Master Password **تمام شد**. هر قابلیتی که یک مدیر رمز عبور لازم داره اینجاست — و هیچ چیز اضافه‌ای نداره.

| کار | چطور |
|---|---|
| ذخیره رمزها | محلی، رمزنگاری‌شده با AES-256-GCM |
| محافظت | PBKDF2-SHA256، ۳۹۰,۰۰۰ تکرار |
| بازیابی | کد ۲۴ کاراکتری |
| به‌روزرسانی | دانلود و نصب یک‌کلیکی |
| زبان | انگلیسی و فارسی با RTL |
| مالکیت | بدون ابر، بدون ردیابی، بدون تلمتری |

بدون نقشه راه. بدون «به‌زودی». همین.

---

## چرا Master Password؟

بیشتر مدیرهای رمز عبور می‌خواهند داده‌هایت روی سرورهایشان باشد. Master Password این‌طور نیست. حتی نمی‌داند تو وجود داری.

| | |
|---|---|
| **طراحی محلی** | رمزهای عبور هرگز از کامپیوترت خارج نمی‌شوند. بدون ابر، بدون همگام‌سازی، بدون ردیابی. |
| **رمزنگاری واقعی** | رمزنگاری احراز هویت‌شده AES-256-GCM با مشتق‌سازی کلید PBKDF2-SHA256 (۳۹۰,۰۰۰ تکرار). |
| **کد بازیابی** | کد ۲۴ کاراکتری که اگر رمز اصلی را فراموش کردی، بازیابی می‌کند. |
| **یک فایل گاوصندوق** | همه‌چیز در یک فایل JSON رمزنگاری‌شده است. پشتیبان‌گیری آسان. |
| **به‌روزرسانی خودکار** | بررسی و دانلود و نصب نسخه جدید از داخل برنامه. |
| **دو زبانه** | پشتیبانی کامل انگلیسی و فارسی با چیدمان راست‌به‌چپ. |

---

## ویژگی‌ها

| ویژگی | توضیح |
|---|---|
| گاوصندوق محلی رمزنگاری‌شده | AES-256-GCM، PBKDF2-SHA256 (۳۹۰ هزار تکرار) |
| رمز عبور اصلی | فقط یک رمز برای یادآوری — همیشه |
| کد بازیابی | کد ۲۴ کاراکتری در فایل جداگانه `recovery.json` |
| افزودن / ویرایش / حذف | مدیریت کامل رمزها |
| URL + باز کردن سایت | آدرس ذخیره کن و با یک کلیک باز کن |
| جستجوی زنده | جستجو در نام سایت، کاربر، دسته یا URL |
| تشخیص رمز تکراری | هشدار وقتی رمز قبلاً استفاده شده |
| تولیدکننده رمز عبور | طول قابل تنظیم، تصادفی رمزنگاری‌شده |
| نشانگر امتیاز امنیت | نمودار دایره‌ای که قدرت کلی گاوصندوق را نشان می‌دهد |
| دسته‌بندی و یادداشت | رمزها را به روش خودت سازمان‌دهی کن |
| کپی نام کاربری / رمز عبور | دکمه‌های جداگانه یک‌کلیکی |
| سطل زباله با بازیابی | حذف نرم — هر رمز حذف‌شده را بازیابی کن |
| علاقه‌مندی‌ها | رمزهای مهم را ستاره‌دار کن، با یک کلیک فیلترشان کن |
| مرتب‌سازی و فیلتر | بر اساس نام، تاریخ، آخرین تغییر یا قدرت |
| تشخیص خودکار آیکون | آیکون‌های SVG خودکار بر اساس سایت |
| نشانگر قدرت رمز | نوار رنگی و برچسب زیر هر کارت |
| آخرین تغییر | زمان آخرین تغییر هر رمز |
| انیمیشن نمایش رمز | نمایش سینمایی با افکت تایپ‌رایتر و شمارش معکوس ۵ ثانیه |
| پشتیبان‌گیری رمزنگاری‌شده | خروجی و ورودی فایل‌های گاوصندوق |
| تغییر رمز عبور اصلی | هر زمان که بخواهی |
| به‌روزرسانی خودکار | دانلود و نصب نسخه جدید از داخل برنامه |
| بررسی به‌روزرسانی | خواندن `version.json` برای نسخه‌های جدید |
| دو زبانه | انگلیسی و فارسی با پشتیبانی راست‌به‌چپ |
| بدون ایموجی | آیکون‌های SVG تمیز در همه‌جا |

---

## دانلود

| فایل | توضیح |
|---|---|
| **[MasterPassword-Setup.exe](https://github.com/Morteza-Sayadi/Master-Password/releases/download/Release_v1.1.1/MasterPassword-Setup.exe)** | نصب‌کننده ویندوز (توصیه‌شده) |
| `MasterPassword.zip` | نسخه پرتابل با `_internal` |

**پیش‌نیاز:** ویندوز ۱۰ یا ۱۱ · [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)

بدون نیاز به پایتون. بدون وابستگی. فقط دانلود کن، دابل‌کلیک کن و شروع کن.

---

## اولین اجرا

1. نصب‌کننده را اجرا کن
2. برنامه **Master Password** را باز کن
3. رمز عبور اصلی خود را بساز (حداقل ۶ کاراکتر)
4. **کد بازیابی** را ذخیره کن — تنها راه بازیابی
5. شروع به ذخیره کردن رمزها کن

> **بازیابی بدون کد وجود ندارد.**
> اگر رمز اصلی و کد بازیابی را گم کنی، داده‌ها برای همیشه غیرقابل بازیابی هستند. این یک باگ نیست — این خود هدف است.

---

## بازیابی

کد ۲۴ کاراکتری موقع راه‌اندازی ساخته و در فایل جداگانه `%USERPROFILE%\.master_password\recovery.json` ذخیره می‌شود.

اگر رمز اصلی را فراموش کردی:

1. روی **رمز عبور را فراموش کردید؟** کلیک کن
2. کد بازیابی را وارد کن
3. رمز عبور اصلی جدید بساز
4. کد بازیابی جدید را ذخیره کن

---

## به‌روزرسانی خودکار

**تنظیمات → بررسی به‌روزرسانی → بررسی به‌روزرسانی** را باز کن. اگر نسخه جدید موجود بود، روی **دانلود و نصب به‌روزرسانی** کلیک کن. برنامه installer را دانلود می‌کند، بی‌صدا اجرا می‌کند و بسته می‌شود.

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
| **فایل بازیابی** | `%USERPROFILE%\.master_password\recovery.json` |
| **شبکه** | صفر (به‌جز بررسی اختیاری به‌روزرسانی) |

هر رمز قبل از رسیدن به دیسک رمزنگاری می‌شود. کلید رمزگشایی فقط در حافظه موقت (RAM) هنگام باز بودن گاوصندوق وجود دارد. وقتی برنامه را قفل کنی، کلید پاک می‌شود.

---

## چطور کار می‌کند

1. **اولین اجرا** — یک رمز عبور اصلی می‌سازی. از آن برای مشتق‌سازی کلید رمزنگاری با PBKDF2 استفاده می‌شود. کلید هرگز از حافظه خارج نمی‌شود.
2. **هر اجرای بعدی** — رمز عبور اصلی را وارد می‌کنی. رمز اشتباه، گاوصندوق قفل می‌ماند. رمز درست، همه‌چیز در حافظه رمزگشایی می‌شود.
3. **وقتی قفل می‌کنی** — کلید از حافظه پاک می‌شود. فایل رمزنگاری‌شده روی دیسک می‌ماند و بدون رمز عبور اصلی غیرقابل خواندن است.
4. **پشتیبان‌ها** — گاوصندوق رمزنگاری‌شده را به هر مسیری صادر کن. روی دستگاه دیگر با همان رمز عبور اصلی واردش کن.

---

## تاریخچه تغییرات

### نسخه ۱.۱.۱ (نهایی)
- فیلد URL + دکمه باز کردن سایت
- تشخیص رمز تکراری با گزینه «با این حال ذخیره کن»
- نمایش آخرین تغییر + گزینه مرتب‌سازی
- نوار جستجوی بهتر با دکمه پاک کردن و جستجو در URL
- کد بازیابی در فایل جداگانه `recovery.json`
- به‌روزرسانی خودکار: دانلود و نصب از داخل برنامه
- بسته‌بندی `_internal` برای اجرای سریع‌تر و هشدار کمتر آنتی‌ویروس
- رفع برچسب دکمه‌های Show/Edit

### نسخه ۱.۱.۰
- کپی نام کاربری و رمز عبور به‌صورت جداگانه
- سطل زباله با بازیابی (حذف نرم)
- علاقه‌مندی‌ها — ستاره‌دار کردن و فیلتر کردن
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

## بعدش چی؟

هیچی. Master Password تمام شد.

تنها کار آینده، نسخه موبایل (BeeWare) است — که یک پروژه جداست، نه آپدیت این پروژه.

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

**پروژه تمام شد.**

</div>

</div>
