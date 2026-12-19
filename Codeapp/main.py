import json
import base64
import secrets
import webbrowser
import urllib.request
import urllib.error
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
import webview

APP_VERSION = "1.0.0"
VERSION_URL = "https://raw.githubusercontent.com/Morteza-Sayadi/Master-Password/main/version.json"


class Vault:
    def __init__(self):
        self.key = None
        self.items = []
        self.salt = None
        self.file = Path.home() / ".master_password" / "vault.json"

    def _derive(self, master, salt):
        kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=390000)
        return kdf.derive(master.encode("utf-8"))

    def exists(self):
        return self.file.exists()

    def create(self, master):
        self.salt = secrets.token_bytes(16)
        self.key = self._derive(master, self.salt)
        self.items = []
        self._save()

    def unlock(self, master):
        try:
            data = json.loads(self.file.read_text(encoding="utf-8"))
            self.salt = base64.b64decode(data["salt"])
            self.key = self._derive(master, self.salt)
            raw = base64.b64decode(data["data"])
            self.items = json.loads(AESGCM(self.key).decrypt(raw[:12], raw[12:], None).decode("utf-8"))
            return True
        except Exception:
            self.key = None
            self.items = []
            return False

    def _encrypt(self, text):
        nonce = secrets.token_bytes(12)
        return base64.b64encode(nonce + AESGCM(self.key).encrypt(nonce, text.encode("utf-8"), None)).decode()

    def _save(self):
        self.file.parent.mkdir(exist_ok=True)
        self.file.write_text(json.dumps({
            "version": APP_VERSION,
            "author": "Morteza Sayadi",
            "salt": base64.b64encode(self.salt).decode(),
            "data": self._encrypt(json.dumps(self.items, ensure_ascii=False)),
        }, indent=2, ensure_ascii=False), encoding="utf-8")

    def add(self, item):
        self.items.insert(0, item)
        self._save()

    def remove(self, i):
        if 0 <= i < len(self.items):
            self.items.pop(i)
            self._save()

    def update(self, i, item):
        if 0 <= i < len(self.items):
            self.items[i] = item
            self._save()

    def list(self):
        return self.items

    def lock(self):
        self.key = None
        self.items = []

    def change_master(self, old, new):
        if not self.unlock(old):
            return False
        self.key = self._derive(new, self.salt)
        self._save()
        return True

    def export_backup(self, path):
        Path(path).write_text(self.file.read_text(encoding="utf-8"), encoding="utf-8")

    def import_backup(self, path, master):
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
            salt = base64.b64decode(data["salt"])
            key = self._derive(master, salt)
            raw = base64.b64decode(data["data"])
            items = json.loads(AESGCM(key).decrypt(raw[:12], raw[12:], None).decode("utf-8"))
            self.salt = secrets.token_bytes(16)
            self.key = self._derive(master, self.salt)
            self.items = items
            self._save()
            return True
        except Exception:
            return False


vault = Vault()


def _version_gt(a, b):
    try:
        return [int(x) for x in a.split(".")] > [int(x) for x in b.split(".")]
    except Exception:
        return False


class Api:
    def has_vault(self):
        return vault.exists()

    def get_version(self):
        return {"version": APP_VERSION, "author": "Morteza Sayadi"}

    def setup(self, master):
        if len(master) < 6:
            return {"ok": False, "error": "Password must be at least 6 characters"}
        if vault.exists():
            return {"ok": False, "error": "Vault already exists"}
        try:
            vault.create(master)
            return {"ok": True}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def login(self, master):
        if vault.unlock(master):
            return {"ok": True, "items": vault.list()}
        return {"ok": False, "error": "Wrong master password"}

    def logout(self):
        vault.lock()
        return {"ok": True}

    def get_items(self):
        return vault.list()

    def add_item(self, item):
        try:
            vault.add(item)
            return {"ok": True}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def remove_item(self, idx):
        try:
            vault.remove(int(idx))
            return {"ok": True}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def update_item(self, idx, item):
        try:
            vault.update(int(idx), item)
            return {"ok": True}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def copy_to_clipboard(self, text):
        try:
            import pyperclip
            pyperclip.copy(text)
            return {"ok": True}
        except Exception:
            return {"ok": False}

    def open_url(self, url):
        try:
            webbrowser.open(url)
            return {"ok": True}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def change_master(self, old, new):
        if len(new) < 6:
            return {"ok": False, "error": "New password too short"}
        if not vault.change_master(old, new):
            return {"ok": False, "error": "Wrong current password"}
        return {"ok": True}

    def export_backup(self, path):
        try:
            vault.export_backup(path)
            return {"ok": True}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def import_backup(self, path, master):
        if vault.import_backup(path, master):
            return {"ok": True, "items": vault.list()}
        return {"ok": False, "error": "Import failed — wrong password or corrupted file"}

    def check_update(self):
        try:
            req = urllib.request.Request(
                VERSION_URL,
                headers={"User-Agent": "MasterPassword", "Cache-Control": "no-cache"},
            )
            with urllib.request.urlopen(req, timeout=6) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            latest = str(data.get("version", "")).lstrip("v")
            notes = data.get("notes", "")
            url = data.get("url", "")
            has_update = _version_gt(latest, APP_VERSION)
            return {
                "ok": True,
                "has_update": has_update,
                "latest": latest,
                "current": APP_VERSION,
                "url": url,
                "notes": notes,
            }
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"ok": False, "error": "version.json not found"}
            return {"ok": False, "error": f"HTTP error {e.code}"}
        except urllib.error.URLError:
            return {"ok": False, "error": "No internet connection"}
        except Exception as e:
            return {"ok": False, "error": str(e)}


HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Master Password</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; font-family:'Segoe UI', Inter, Tahoma, sans-serif; }
html, body { height:100%; overflow:hidden; }
body { background:#06060a; color:#e6e9f0; position:relative; }
body::before {
  content:''; position:fixed; inset:0; pointer-events:none; z-index:0;
  background:
    radial-gradient(circle at 25% 15%, rgba(99,102,241,.18), transparent 45%),
    radial-gradient(circle at 75% 85%, rgba(45,226,166,.15), transparent 50%),
    radial-gradient(circle at 50% 50%, rgba(139,92,246,.08), transparent 60%);
  animation:bgShift 12s ease-in-out infinite;
}
@keyframes bgShift { 0%,100% { opacity:1; } 50% { opacity:.85; } }

.auth-wrap { position:fixed; inset:0; display:flex; align-items:center; justify-content:center; z-index:10; animation:fadeIn .4s ease; }
@keyframes fadeIn { from { opacity:0; } to { opacity:1; } }
.auth-card {
  width:440px; background:rgba(14,15,22,.9); backdrop-filter: blur(30px);
  border:1px solid rgba(139,92,246,.25); border-radius:24px; padding:40px 36px;
  box-shadow:0 40px 100px -30px rgba(0,0,0,.9), 0 0 100px rgba(139,92,246,.15);
  animation:cardIn .5s cubic-bezier(.4,0,.2,1);
}
@keyframes cardIn { from { opacity:0; transform:translateY(20px) scale(.97); } to { opacity:1; transform:translateY(0) scale(1); } }
.auth-logo { display:flex; flex-direction:column; align-items:center; gap:14px; margin-bottom:28px; }
.vault-icon {
  width:80px; height:80px; border-radius:20px;
  background:linear-gradient(135deg, rgba(139,92,246,.25), rgba(45,226,166,.15));
  border:1px solid rgba(139,92,246,.4);
  display:flex; align-items:center; justify-content:center; font-size:36px;
  box-shadow:0 0 40px rgba(139,92,246,.35), inset 0 0 20px rgba(45,226,166,.1);
  animation:float 3s ease-in-out infinite;
}
@keyframes float { 0%,100% { transform:translateY(0); } 50% { transform:translateY(-6px); } }
.auth-logo h1 {
  font-size:20px; letter-spacing:3px; text-transform:uppercase; font-weight:800;
  background:linear-gradient(90deg,#fff,#8b5cf6,#2de2a6);
  -webkit-background-clip:text; background-clip:text; color:transparent;
}
.auth-logo p { color:#6b7280; font-size:12px; letter-spacing:1px; }
.field { margin-bottom:16px; }
.field label {
  display:block; font-size:10px; color:#8b92a5; margin-bottom:8px;
  letter-spacing:2px; text-transform:uppercase; font-weight:600;
}
html[dir="rtl"] .field label { letter-spacing:0; }
.field input {
  width:100%; background:rgba(20,22,32,.9); border:1px solid rgba(255,255,255,.07);
  border-radius:11px; padding:13px 15px; color:#e6e9f0; font-size:13px; outline:none; transition:.25s;
}
.field input:focus { border-color:rgba(139,92,246,.7); box-shadow:0 0 0 3px rgba(139,92,246,.15); }
.field input::placeholder { color:#4b5563; }
.btn {
  width:100%; background:linear-gradient(135deg,#8b5cf6,#6366f1); color:#fff;
  border:none; border-radius:12px; padding:14px; font-size:12px; font-weight:800;
  cursor:pointer; letter-spacing:2px; text-transform:uppercase;
  box-shadow:0 10px 30px rgba(139,92,246,.4); transition:.25s;
}
html[dir="rtl"] .btn { letter-spacing:0; }
.btn:hover { transform:translateY(-2px); box-shadow:0 14px 40px rgba(139,92,246,.55); }
.btn:disabled { opacity:.5; cursor:not-allowed; }
.auth-error { color:#ff6b6b; font-size:11px; margin-top:10px; text-align:center; min-height:16px; }
.auth-hint { text-align:center; color:#4b5563; font-size:10px; margin-top:16px; }

.app { height:100vh; display:flex; flex-direction:column; position:relative; z-index:2; animation:fadeIn .4s ease; }
.topbar {
  display:flex; align-items:center; justify-content:space-between;
  padding:16px 28px; background:rgba(14,15,22,.7); backdrop-filter: blur(20px);
  border-bottom:1px solid rgba(139,92,246,.15);
}
.brand { display:flex; align-items:center; gap:12px; }
.brand-mark {
  width:38px; height:38px; border-radius:11px;
  background:linear-gradient(135deg,#8b5cf6,#2de2a6);
  display:flex; align-items:center; justify-content:center; font-size:17px;
  box-shadow:0 0 20px rgba(139,92,246,.5); animation:glowPulse 3s ease-in-out infinite;
}
@keyframes glowPulse { 0%,100% { box-shadow:0 0 20px rgba(139,92,246,.5); } 50% { box-shadow:0 0 30px rgba(139,92,246,.8); } }
.brand h1 { font-size:14px; letter-spacing:2.5px; text-transform:uppercase; font-weight:800; }
html[dir="rtl"] .brand h1 { letter-spacing:0; }
.brand .ver { color:#4b5563; font-size:9px; margin-left:6px; }
.tabs { display:flex; gap:6px; }
.tab {
  padding:8px 16px; border-radius:9px; font-size:10px; cursor:pointer;
  color:#8b92a5; border:1px solid transparent; letter-spacing:1.5px;
  text-transform:uppercase; font-weight:700; transition:.2s;
}
html[dir="rtl"] .tab { letter-spacing:0; }
.tab:hover { color:#e6e9f0; background:rgba(139,92,246,.08); }
.tab.active { color:#a78bfa; background:rgba(139,92,246,.15); border-color:rgba(139,92,246,.4); }
.top-actions { display:flex; align-items:center; gap:10px; }
.lock-btn {
  background:rgba(58,26,26,.7); border:1px solid rgba(229,72,77,.3); color:#ff8a8a;
  border-radius:9px; padding:8px 14px; font-size:10px; cursor:pointer;
  letter-spacing:1.5px; text-transform:uppercase; font-weight:700; transition:.2s;
}
html[dir="rtl"] .lock-btn { letter-spacing:0; }
.lock-btn:hover { background:rgba(82,32,32,.9); transform:translateY(-1px); }

.content { flex:1; display:grid; grid-template-columns: 320px 1fr; gap:20px; padding:24px 28px; overflow:hidden; }
.left-panel { display:flex; flex-direction:column; gap:16px; overflow-y:auto; }
.gauge-card {
  background:rgba(14,15,22,.85); backdrop-filter: blur(20px);
  border:1px solid rgba(139,92,246,.2); border-radius:20px; padding:24px;
  display:flex; flex-direction:column; align-items:center; gap:16px;
  animation:cardIn .5s ease both;
}
.gauge-wrap { position:relative; width:180px; height:180px; }
.gauge-svg { transform:rotate(-90deg); }
.gauge-value { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; }
.gauge-value .num { font-size:38px; font-weight:900; line-height:1; background:linear-gradient(135deg,#fff,#a78bfa); -webkit-background-clip:text; background-clip:text; color:transparent; }
.gauge-value .lbl { font-size:9px; color:#8b92a5; letter-spacing:2px; text-transform:uppercase; margin-top:6px; }
html[dir="rtl"] .gauge-value .lbl { letter-spacing:0; }
.gauge-title { font-size:11px; color:#a78bfa; letter-spacing:2px; text-transform:uppercase; font-weight:700; }
html[dir="rtl"] .gauge-title { letter-spacing:0; }
.mini-stats { display:grid; grid-template-columns:1fr 1fr; gap:10px; width:100%; }
.mini-stat { background:rgba(20,22,32,.8); border:1px solid rgba(255,255,255,.05); border-radius:12px; padding:12px; text-align:center; transition:.2s; }
.mini-stat:hover { transform:translateY(-2px); border-color:rgba(139,92,246,.3); }
.mini-stat .v { font-size:20px; font-weight:900; color:#fff; }
.mini-stat .l { font-size:9px; color:#6b7280; letter-spacing:1.5px; text-transform:uppercase; margin-top:3px; }
html[dir="rtl"] .mini-stat .l { letter-spacing:0; }
.mini-stat.strong .v { color:#2de2a6; }
.mini-stat.weak .v { color:#ef4444; }
.info-card { background:rgba(14,15,22,.85); border:1px solid rgba(255,255,255,.05); border-radius:16px; padding:18px; animation:cardIn .5s ease both; animation-delay:.1s; }
.info-card h4 { font-size:10px; color:#8b92a5; letter-spacing:2px; text-transform:uppercase; font-weight:700; margin-bottom:12px; }
html[dir="rtl"] .info-card h4 { letter-spacing:0; }
.info-row { display:flex; justify-content:space-between; padding:8px 0; border-bottom:1px solid rgba(255,255,255,.04); font-size:11px; }
.info-row:last-child { border-bottom:none; }
.info-row .k { color:#6b7280; }
.info-row .v { color:#a78bfa; font-weight:700; }

.right-panel { display:flex; flex-direction:column; gap:16px; overflow:hidden; }
.search-bar { display:flex; gap:10px; animation:cardIn .5s ease both; animation-delay:.15s; }
.search-bar input {
  flex:1; background:rgba(14,15,22,.85); border:1px solid rgba(255,255,255,.07);
  border-radius:12px; padding:13px 18px; color:#e6e9f0; font-size:13px; outline:none; transition:.25s;
}
.search-bar input:focus { border-color:rgba(139,92,246,.5); box-shadow:0 0 0 3px rgba(139,92,246,.12); }
.add-btn {
  background:linear-gradient(135deg,#2de2a6,#10b981); color:#03120d; border:none;
  border-radius:12px; padding:13px 22px; font-size:11px; font-weight:800;
  cursor:pointer; letter-spacing:1.5px; text-transform:uppercase;
  box-shadow:0 8px 24px rgba(45,226,166,.35); transition:.25s; white-space:nowrap;
}
html[dir="rtl"] .add-btn { letter-spacing:0; }
.add-btn:hover { transform:translateY(-2px); box-shadow:0 12px 32px rgba(45,226,166,.5); }

.grid { flex:1; overflow-y:auto; display:grid; grid-template-columns:repeat(auto-fill, minmax(280px, 1fr)); gap:14px; padding-right:4px; align-content:start; }
.cred-card {
  background:rgba(14,15,22,.85); backdrop-filter: blur(14px);
  border:1px solid rgba(255,255,255,.05); border-radius:16px; padding:16px;
  position:relative; overflow:hidden; transition:.25s; animation:cardIn .4s ease both;
}
.cred-card:hover { border-color:rgba(139,92,246,.4); transform:translateY(-3px); box-shadow:0 20px 40px -20px rgba(139,92,246,.4); }
.cred-card::before { content:''; position:absolute; top:0; left:0; right:0; height:3px; background:linear-gradient(90deg, #2de2a6, #a78bfa); }
.cred-card.weak::before { background:linear-gradient(90deg, #ef4444, #f59e0b); }
.cred-card.medium::before { background:linear-gradient(90deg, #f59e0b, #eab308); }
.cred-head { display:flex; align-items:center; gap:12px; margin-bottom:14px; }
.cred-icon {
  width:44px; height:44px; border-radius:11px;
  background:rgba(139,92,246,.1); border:1px solid rgba(139,92,246,.25);
  display:flex; align-items:center; justify-content:center; font-size:19px; flex-shrink:0; transition:.25s;
}
.cred-card:hover .cred-icon { transform:scale(1.08) rotate(-4deg); }
.cred-name { flex:1; min-width:0; }
.cred-name h5 { font-size:14px; font-weight:700; margin-bottom:2px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.cred-name .cat { font-size:9px; color:#a78bfa; letter-spacing:1.5px; text-transform:uppercase; font-weight:600; }
html[dir="rtl"] .cred-name .cat { letter-spacing:0; }
.cred-field {
  background:rgba(20,22,32,.8); border-radius:9px; padding:9px 12px; margin-bottom:8px;
  display:flex; align-items:center; justify-content:space-between; gap:8px;
}
.cred-field .lbl { font-size:9px; color:#6b7280; letter-spacing:1.5px; text-transform:uppercase; font-weight:600; flex-shrink:0; }
html[dir="rtl"] .cred-field .lbl { letter-spacing:0; }
.cred-field .val { font-size:11px; color:#c5d3de; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; flex:1; text-align:right; }
html[dir="rtl"] .cred-field .val { text-align:left; }
.cred-field .val.pass { color:#2de2a6; letter-spacing:1px; }
.cred-actions { display:flex; gap:6px; margin-top:12px; }
.cred-actions button {
  flex:1; background:rgba(20,22,32,.9); border:1px solid rgba(255,255,255,.06);
  color:#c5d3de; border-radius:9px; padding:8px; font-size:10px; cursor:pointer;
  letter-spacing:1px; text-transform:uppercase; font-weight:700; transition:.2s;
}
html[dir="rtl"] .cred-actions button { letter-spacing:0; }
.cred-actions button:hover { background:rgba(139,92,246,.15); border-color:rgba(139,92,246,.4); color:#a78bfa; transform:translateY(-1px); }
.cred-actions .del:hover { background:rgba(82,32,32,.9); border-color:rgba(239,68,68,.5); color:#ff8a8a; }

.empty { grid-column:1/-1; text-align:center; color:#4b5563; padding:60px 20px; font-size:12px; letter-spacing:1px; }
.empty .big { font-size:56px; margin-bottom:16px; opacity:.3; animation:float 3s ease-in-out infinite; }

.settings-wrap { max-width:680px; margin:0 auto; width:100%; display:flex; flex-direction:column; gap:16px; overflow-y:auto; padding:4px; }
.settings-card {
  background:rgba(14,15,22,.85); backdrop-filter: blur(20px);
  border:1px solid rgba(139,92,246,.2); border-radius:16px; padding:24px;
  animation:cardIn .4s ease both;
}
.card-title { font-size:12px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; color:#a78bfa; margin-bottom:18px; }
html[dir="rtl"] .card-title { letter-spacing:0; }
.btn-row { display:flex; gap:10px; margin-top:12px; }
.btn-row button { flex:1; margin-top:0; }

.update-box { display:flex; flex-direction:column; gap:12px; }
.update-row { display:flex; justify-content:space-between; align-items:center; padding:10px 12px; background:rgba(20,22,32,.8); border-radius:10px; font-size:12px; }
.update-row .label { color:#8b92a5; letter-spacing:1px; text-transform:uppercase; font-size:10px; font-weight:600; }
html[dir="rtl"] .update-row .label { letter-spacing:0; }
.version-badge { background:rgba(139,92,246,.15); color:#a78bfa; padding:4px 12px; border-radius:20px; font-size:11px; font-weight:700; font-family:monospace; }
.update-status { padding:12px 14px; border-radius:10px; font-size:11px; background:rgba(20,22,32,.8); border:1px solid rgba(255,255,255,.05); color:#6b7280; text-align:center; transition:.3s; }
.update-status.checking { color:#a78bfa; border-color:rgba(139,92,246,.3); }
.update-status.current { color:#2de2a6; border-color:rgba(45,226,166,.3); background:rgba(45,226,166,.05); }
.update-status.available { color:#f59e0b; border-color:rgba(245,158,11,.3); background:rgba(245,158,11,.05); }
.update-status.error { color:#ff6b6b; border-color:rgba(239,68,68,.3); background:rgba(239,68,68,.05); }

.about-box { display:flex; flex-direction:column; gap:8px; }
.about-row { display:flex; justify-content:space-between; padding:8px 12px; background:rgba(20,22,32,.8); border-radius:9px; font-size:12px; }
.about-row .k { color:#8b92a5; letter-spacing:1px; text-transform:uppercase; font-size:10px; font-weight:600; }
html[dir="rtl"] .about-row .k { letter-spacing:0; }
.about-row .v { color:#e6e9f0; font-weight:600; }
.about-row .v.accent { color:#2de2a6; }

.modal-overlay { position:fixed; inset:0; background:rgba(3,3,6,.85); backdrop-filter: blur(10px); display:none; align-items:center; justify-content:center; z-index:20; }
.modal-overlay.show { display:flex; animation:fadeIn .2s ease; }
.modal {
  width:500px; background:rgba(14,15,22,.98); border:1px solid rgba(139,92,246,.3);
  border-radius:20px; padding:30px; max-height:90vh; overflow-y:auto;
  box-shadow:0 40px 100px -30px rgba(0,0,0,.9), 0 0 80px rgba(139,92,246,.15);
  animation:cardIn .3s cubic-bezier(.4,0,.2,1);
}
.modal h3 { font-size:15px; margin-bottom:22px; letter-spacing:2px; text-transform:uppercase; font-weight:800; color:#e6e9f0; }
html[dir="rtl"] .modal h3 { letter-spacing:0; }
.modal .row { display:flex; gap:12px; }
.modal .row .field { flex:1; }
.modal-actions { display:flex; gap:10px; margin-top:20px; }
.modal-actions .btn, .modal-actions .btn-ghost { flex:1; margin-top:0; }
.btn-ghost {
  background:rgba(20,22,32,.9); border:1px solid rgba(255,255,255,.08); color:#c5d3de;
  border-radius:12px; padding:14px; font-size:11px; font-weight:700; cursor:pointer;
  letter-spacing:1.5px; text-transform:uppercase; transition:.2s;
}
html[dir="rtl"] .btn-ghost { letter-spacing:0; }
.btn-ghost:hover { background:rgba(30,32,44,.9); transform:translateY(-2px); border-color:rgba(139,92,246,.3); }
.eye-btn { position:absolute; left:14px; top:38px; background:none; border:none; color:#6b7280; cursor:pointer; font-size:14px; }
html[dir="rtl"] .eye-btn { left:auto; right:14px; }
.eye-btn:hover { color:#a78bfa; }
.gen-btn {
  background:rgba(45,226,166,.1); border:1px solid rgba(45,226,166,.3); color:#2de2a6;
  border-radius:9px; padding:8px 14px; font-size:10px; cursor:pointer; margin-top:10px;
  letter-spacing:1.5px; text-transform:uppercase; font-weight:700; transition:.2s;
}
html[dir="rtl"] .gen-btn { letter-spacing:0; }
.gen-btn:hover { background:rgba(45,226,166,.2); transform:translateY(-1px); }
.strength-meter { margin-top:10px; height:4px; border-radius:2px; background:rgba(255,255,255,.05); overflow:hidden; }
.strength-meter-fill { height:100%; transition:.3s; }

.hidden { display:none !important; }
.toast {
  position:fixed; bottom:26px; left:50%; transform:translateX(-50%) translateY(100px);
  background:rgba(14,15,22,.98); border:1px solid rgba(139,92,246,.4); color:#a78bfa;
  padding:13px 24px; border-radius:12px; font-size:11px; z-index:30;
  transition:.3s cubic-bezier(.4,0,.2,1); opacity:0; font-weight:700;
  box-shadow:0 20px 50px rgba(0,0,0,.6);
}
.toast.show { transform:translateX(-50%) translateY(0); opacity:1; }
.toast.error { border-color:rgba(239,68,68,.5); color:#ff6b6b; }
.toast.success { border-color:rgba(45,226,166,.5); color:#2de2a6; }

::-webkit-scrollbar { width:8px; }
::-webkit-scrollbar-track { background:transparent; }
::-webkit-scrollbar-thumb { background:rgba(139,92,246,.2); border-radius:4px; }
::-webkit-scrollbar-thumb:hover { background:rgba(139,92,246,.4); }
</style>
</head>
<body>

<div class="auth-wrap hidden" id="setupPage">
  <div class="auth-card">
    <div class="auth-logo">
      <div class="vault-icon">🔐</div>
      <h1>Master Password</h1>
      <p data-i18n="setup_sub">First launch · Create your master key</p>
    </div>
    <div class="field">
      <label data-i18n="label_master">Master Password</label>
      <input id="setupPass" type="password" data-i18n-ph="ph_min6" placeholder="Minimum 6 characters">
    </div>
    <div class="field">
      <label data-i18n="label_confirm">Confirm Password</label>
      <input id="setupPass2" type="password" data-i18n-ph="ph_repeat" placeholder="Repeat password" onkeydown="if(event.key==='Enter') setupMaster()">
    </div>
    <button class="btn" id="setupBtn" onclick="setupMaster()" data-i18n="btn_initialize">Initialize Vault</button>
    <div class="auth-error" id="setupError"></div>
    <div class="auth-hint" data-i18n="hint_local">Your password never leaves this device</div>
  </div>
</div>

<div class="auth-wrap hidden" id="loginPage">
  <div class="auth-card">
    <div class="auth-logo">
      <div class="vault-icon">🛡</div>
      <h1>Master Password</h1>
      <p data-i18n="login_sub">Enter your master key to unlock</p>
    </div>
    <div class="field">
      <label data-i18n="label_master">Master Password</label>
      <input id="loginPass" type="password" data-i18n-ph="ph_enter_master" placeholder="Master password..." onkeydown="if(event.key==='Enter') login()">
    </div>
    <button class="btn" id="loginBtn" onclick="login()" data-i18n="btn_unlock">Unlock</button>
    <div class="auth-error" id="loginError"></div>
    <div class="auth-hint">Powered By <b style="color:#a78bfa">Morteza Sayadi</b> · v1.0.0</div>
  </div>
</div>

<div class="app hidden" id="appPage">
  <div class="topbar">
    <div class="brand">
      <div class="brand-mark">🔐</div>
      <h1><span data-i18n="brand_title">Master Password</span> <span class="ver">v1.0.0</span></h1>
    </div>
    <div class="tabs">
      <div class="tab active" data-tab="vault" onclick="switchTab('vault')" data-i18n="tab_vault">Vault</div>
      <div class="tab" data-tab="generator" onclick="switchTab('generator')" data-i18n="tab_generator">Generator</div>
      <div class="tab" data-tab="settings" onclick="switchTab('settings')" data-i18n="tab_settings">Settings</div>
    </div>
    <div class="top-actions">
      <button class="lock-btn" onclick="logout()" data-i18n="btn_lock">🔒 Lock</button>
    </div>
  </div>

  <div class="content" id="vaultView">
    <div class="left-panel">
      <div class="gauge-card">
        <div class="gauge-title" data-i18n="gauge_title">Security Score</div>
        <div class="gauge-wrap">
          <svg class="gauge-svg" width="180" height="180">
            <circle cx="90" cy="90" r="78" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="12"/>
            <circle id="gaugeArc" cx="90" cy="90" r="78" fill="none" stroke="url(#gaugeGrad)" stroke-width="12"
                    stroke-linecap="round" stroke-dasharray="490" stroke-dashoffset="490"
                    style="transition:stroke-dashoffset 1.2s cubic-bezier(.4,0,.2,1);"/>
            <defs>
              <linearGradient id="gaugeGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#8b5cf6"/>
                <stop offset="100%" stop-color="#2de2a6"/>
              </linearGradient>
            </defs>
          </svg>
          <div class="gauge-value">
            <div class="num" id="gaugeNum">0%</div>
            <div class="lbl" data-i18n="gauge_lbl">Overall</div>
          </div>
        </div>
        <div class="mini-stats">
          <div class="mini-stat strong"><div class="v" id="miniStrong">0</div><div class="l" data-i18n="stat_strong">Strong</div></div>
          <div class="mini-stat weak"><div class="v" id="miniWeak">0</div><div class="l" data-i18n="stat_weak">Weak</div></div>
        </div>
      </div>
      <div class="info-card">
        <h4 data-i18n="info_title">Vault Info</h4>
        <div class="info-row"><span class="k" data-i18n="info_total">Total entries</span><span class="v" id="infoTotal">0</span></div>
        <div class="info-row"><span class="k" data-i18n="info_cipher">Encryption</span><span class="v">AES-256-GCM</span></div>
        <div class="info-row"><span class="k" data-i18n="info_kdf">Key derivation</span><span class="v">PBKDF2</span></div>
        <div class="info-row"><span class="k" data-i18n="info_status">Status</span><span class="v" style="color:#2de2a6" data-i18n="info_unlocked">● Unlocked</span></div>
        <div class="info-row"><span class="k" data-i18n="info_author">Author</span><span class="v">Morteza Sayadi</span></div>
      </div>
    </div>
    <div class="right-panel">
      <div class="search-bar">
        <input id="search" data-i18n-ph="ph_search" placeholder="Search credentials..." oninput="render()">
        <button class="add-btn" onclick="openAdd()" data-i18n="btn_new">+ New Credential</button>
      </div>
      <div class="grid" id="list"></div>
    </div>
  </div>

  <div class="content hidden" id="genView" style="grid-template-columns: 1fr;">
    <div class="modal" style="width:100%; max-width:620px; margin:auto;">
      <h3 data-i18n="gen_title">Password Generator</h3>
      <div class="field">
        <label data-i18n="gen_label_out">Generated Password</label>
        <input id="genOut" readonly style="font-family:monospace; color:#2de2a6; letter-spacing:1.5px; font-size:14px;">
      </div>
      <div class="row">
        <div class="field">
          <label data-i18n="gen_label_len">Length</label>
          <input id="genLen" type="number" value="20" min="8" max="64" oninput="genPassword()">
        </div>
        <div class="field">
          <label>&nbsp;</label>
          <button class="btn" style="margin-top:0;" onclick="genPassword()" data-i18n="gen_btn">⚡ Generate</button>
        </div>
      </div>
      <div class="modal-actions">
        <button class="btn-ghost" onclick="copyGen()" data-i18n="gen_copy">Copy to Clipboard</button>
      </div>
    </div>
  </div>

  <div class="content hidden" id="setView" style="grid-template-columns: 1fr;">
    <div class="settings-wrap">
      <div class="settings-card">
        <div class="card-title" data-i18n="set_master_title">🔑 Change Master Password</div>
        <div class="field">
          <label data-i18n="set_current">Current Master Password</label>
          <input id="oldMaster" type="password" data-i18n-ph="set_current_ph" placeholder="Current password">
        </div>
        <div class="field">
          <label data-i18n="set_new">New Master Password</label>
          <input id="newMaster" type="password" data-i18n-ph="set_new_ph" placeholder="New password (min 6)">
        </div>
        <div class="field">
          <label data-i18n="label_confirm">Confirm Password</label>
          <input id="newMaster2" type="password" data-i18n-ph="ph_repeat" placeholder="Repeat new password">
        </div>
        <button class="btn" onclick="changeMaster()" data-i18n="set_btn_change">Change Master Password</button>
      </div>

      <div class="settings-card">
        <div class="card-title" data-i18n="set_backup_title">💾 Backup & Restore</div>
        <div class="field">
          <label data-i18n="set_backup_path">Backup File Path</label>
          <input id="backupPath" data-i18n-ph="set_backup_ph" placeholder="C:\Users\You\vault-backup.json">
        </div>
        <div class="btn-row">
          <button class="btn-ghost" onclick="exportBackup()" data-i18n="set_export">📤 Export Backup</button>
          <button class="btn-ghost" onclick="importBackup()" data-i18n="set_import">📥 Import Backup</button>
        </div>
      </div>

      <div class="settings-card">
        <div class="card-title" data-i18n="set_update_title">🔄 Update Checker</div>
        <div class="update-box">
          <div class="update-row">
            <span class="label" data-i18n="set_current_version">Current Version</span>
            <span class="version-badge" id="currentVersion">v1.0.0</span>
          </div>
          <div class="update-row">
            <span class="label" data-i18n="set_latest_version">Latest Version</span>
            <span class="version-badge" id="latestVersion">—</span>
          </div>
          <div class="update-status" id="updateStatus" data-i18n="set_update_idle">Click below to check for updates</div>
          <button class="btn" id="checkUpdateBtn" onclick="checkUpdate()" data-i18n="set_update_btn">Check for Updates</button>
        </div>
      </div>

      <div class="settings-card">
        <div class="card-title" data-i18n="set_lang_title">🌐 Language</div>
        <div class="btn-row">
          <button class="btn-ghost" onclick="setLang('en')" id="langEn">English</button>
          <button class="btn-ghost" onclick="setLang('fa')" id="langFa">فارسی</button>
        </div>
      </div>

      <div class="settings-card">
        <div class="card-title" data-i18n="set_about_title">ℹ️ About</div>
        <div class="about-box">
          <div class="about-row"><span class="k" data-i18n="about_app">Application</span><span class="v">Master Password</span></div>
          <div class="about-row"><span class="k" data-i18n="about_version">Version</span><span class="v accent">1.0.0</span></div>
          <div class="about-row"><span class="k" data-i18n="info_cipher">Encryption</span><span class="v">AES-256-GCM</span></div>
          <div class="about-row"><span class="k" data-i18n="about_kdf">Key Derivation</span><span class="v">PBKDF2-SHA256 · 390k</span></div>
          <div class="about-row"><span class="k" data-i18n="info_author">Author</span><span class="v accent">Morteza Sayadi</span></div>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="modal-overlay" id="addModal">
  <div class="modal">
    <h3 id="modalTitle" data-i18n="modal_new">New Credential</h3>
    <div class="field">
      <label data-i18n="modal_site">Site / App</label>
      <input id="fSite" data-i18n-ph="modal_site_ph" placeholder="e.g. github.com">
    </div>
    <div class="field">
      <label data-i18n="modal_user">Username</label>
      <input id="fUser" data-i18n-ph="modal_user_ph" placeholder="ali@example.com">
    </div>
    <div class="field" style="position:relative;">
      <label data-i18n="modal_pass">Password</label>
      <input id="fPass" type="password" data-i18n-ph="modal_pass_ph" placeholder="Password..." oninput="updateStrength()">
      <button class="eye-btn" onclick="togglePass()">👁</button>
      <div class="strength-meter"><div class="strength-meter-fill" id="strengthFill" style="width:0%; background:#ef4444;"></div></div>
    </div>
    <button class="gen-btn" onclick="generatePass()" data-i18n="modal_gen">⚡ Generate Strong</button>
    <div class="row" style="margin-top:16px;">
      <div class="field">
        <label data-i18n="modal_cat">Category</label>
        <input id="fCat" data-i18n-ph="modal_cat_ph" placeholder="e.g. Development">
      </div>
      <div class="field">
        <label data-i18n="modal_note">Note</label>
        <input id="fNote" placeholder="...">
      </div>
    </div>
    <div class="modal-actions">
      <button class="btn-ghost" onclick="closeAdd()" data-i18n="btn_cancel">Cancel</button>
      <button class="btn" onclick="savePassword()" data-i18n="btn_save">Save</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
let items = [];
let showPass = false;
let editIndex = -1;
let currentLang = 'en';

try { currentLang = localStorage.getItem('mp_lang') || 'en'; } catch(e) {}

const VIEW_MAP = { vault: 'vaultView', generator: 'genView', settings: 'setView' };

const I18N = {
  en: {
    setup_sub: "First launch · Create your master key",
    login_sub: "Enter your master key to unlock",
    label_master: "Master Password",
    label_confirm: "Confirm Password",
    ph_min6: "Minimum 6 characters",
    ph_repeat: "Repeat password",
    ph_enter_master: "Master password...",
    btn_initialize: "Initialize Vault",
    btn_unlock: "Unlock",
    btn_lock: "🔒 Lock",
    hint_local: "Your password never leaves this device",
    brand_title: "Master Password",
    tab_vault: "Vault",
    tab_generator: "Generator",
    tab_settings: "Settings",
    gauge_title: "Security Score",
    gauge_lbl: "Overall",
    stat_strong: "Strong",
    stat_weak: "Weak",
    info_title: "Vault Info",
    info_total: "Total entries",
    info_cipher: "Encryption",
    info_kdf: "Key derivation",
    info_status: "Status",
    info_unlocked: "● Unlocked",
    info_author: "Author",
    ph_search: "Search credentials...",
    btn_new: "+ New Credential",
    gen_title: "Password Generator",
    gen_label_out: "Generated Password",
    gen_label_len: "Length",
    gen_btn: "⚡ Generate",
    gen_copy: "Copy to Clipboard",
    set_master_title: "🔑 Change Master Password",
    set_current: "Current Master Password",
    set_current_ph: "Current password",
    set_new: "New Master Password",
    set_new_ph: "New password (min 6)",
    set_btn_change: "Change Master Password",
    set_backup_title: "💾 Backup & Restore",
    set_backup_path: "Backup File Path",
    set_backup_ph: "C:\\Users\\You\\vault-backup.json",
    set_export: "📤 Export Backup",
    set_import: "📥 Import Backup",
    set_update_title: "🔄 Update Checker",
    set_current_version: "Current Version",
    set_latest_version: "Latest Version",
    set_update_idle: "Click below to check for updates",
    set_update_btn: "Check for Updates",
    set_lang_title: "🌐 Language",
    set_about_title: "ℹ️ About",
    about_app: "Application",
    about_version: "Version",
    about_kdf: "Key Derivation",
    modal_new: "New Credential",
    modal_edit: "Edit Credential",
    modal_site: "Site / App",
    modal_site_ph: "e.g. github.com",
    modal_user: "Username",
    modal_user_ph: "ali@example.com",
    modal_pass: "Password",
    modal_pass_ph: "Password...",
    modal_gen: "⚡ Generate Strong",
    modal_cat: "Category",
    modal_cat_ph: "e.g. Development",
    modal_note: "Note",
    btn_cancel: "Cancel",
    btn_save: "Save",
    msg_vault_init: "Vault initialized",
    msg_wrong_master: "Wrong master password",
    msg_locked: "Vault locked",
    msg_copied: "Password copied",
    msg_copy_fail: "Copy failed",
    msg_deleted: "Deleted",
    msg_saved: "Saved",
    msg_updated: "Updated",
    msg_req_fields: "Site and password required",
    msg_master_changed: "Master password changed",
    msg_short: "Password too short",
    msg_mismatch: "Passwords do not match",
    msg_backup_path: "Enter backup path",
    msg_backup_exported: "Backup exported",
    msg_backup_imported: "Backup imported",
    msg_import_master: "Enter the master password of the backup:",
    msg_delete_confirm: "Delete this credential?",
    msg_empty_list: "No credentials yet — add your first one",
    msg_no_results: "No results found",
    msg_checking: "⏳ Checking for updates...",
    msg_uptodate: "✅ You are on the latest version",
    msg_update_available: "✨ Update available — click to download",
    update_check_btn: "Checking...",
    update_check_btn_normal: "Check for Updates",
    cat_general: "General",
    stat_avg: "Overall"
  },
  fa: {
    setup_sub: "اولین اجرا · رمز عبور اصلی خود را بسازید",
    login_sub: "برای باز کردن قفل، رمز عبور اصلی را وارد کنید",
    label_master: "رمز عبور اصلی",
    label_confirm: "تکرار رمز عبور",
    ph_min6: "حداقل ۶ کاراکتر",
    ph_repeat: "رمز عبور را تکرار کنید",
    ph_enter_master: "رمز عبور اصلی...",
    btn_initialize: "راه‌اندازی گاوصندوق",
    btn_unlock: "باز کردن قفل",
    btn_lock: "🔒 قفل کردن",
    hint_local: "رمز عبور شما هرگز از این دستگاه خارج نمی‌شود",
    brand_title: "رمز عبور اصلی",
    tab_vault: "گاوصندوق",
    tab_generator: "تولید رمز",
    tab_settings: "تنظیمات",
    gauge_title: "امتیاز امنیت",
    gauge_lbl: "کلی",
    stat_strong: "قوی",
    stat_weak: "ضعیف",
    info_title: "اطلاعات گاوصندوق",
    info_total: "تعداد کل",
    info_cipher: "رمزنگاری",
    info_kdf: "مشتق کلید",
    info_status: "وضعیت",
    info_unlocked: "● باز",
    info_author: "سازنده",
    ph_search: "جستجو در رمزها...",
    btn_new: "+ رمز جدید",
    gen_title: "تولیدکننده رمز عبور",
    gen_label_out: "رمز تولیدشده",
    gen_label_len: "طول",
    gen_btn: "⚡ تولید",
    gen_copy: "کپی به کلیپ‌بورد",
    set_master_title: "🔑 تغییر رمز عبور اصلی",
    set_current: "رمز عبور اصلی فعلی",
    set_current_ph: "رمز عبور فعلی",
    set_new: "رمز عبور اصلی جدید",
    set_new_ph: "رمز جدید (حداقل ۶ کاراکتر)",
    set_btn_change: "تغییر رمز عبور اصلی",
    set_backup_title: "💾 پشتیبان‌گیری و بازیابی",
    set_backup_path: "مسیر فایل پشتیبان",
    set_backup_ph: "C:\\Users\\You\\vault-backup.json",
    set_export: "📤 خروجی پشتیبان",
    set_import: "📥 ورودی پشتیبان",
    set_update_title: "🔄 بررسی به‌روزرسانی",
    set_current_version: "نسخه فعلی",
    set_latest_version: "آخرین نسخه",
    set_update_idle: "برای بررسی به‌روزرسانی کلیک کنید",
    set_update_btn: "بررسی به‌روزرسانی",
    set_lang_title: "🌐 زبان",
    set_about_title: "ℹ️ درباره",
    about_app: "برنامه",
    about_version: "نسخه",
    about_kdf: "مشتق کلید",
    modal_new: "رمز جدید",
    modal_edit: "ویرایش رمز",
    modal_site: "نام سایت / برنامه",
    modal_site_ph: "مثلاً github.com",
    modal_user: "نام کاربری",
    modal_user_ph: "ali@example.com",
    modal_pass: "رمز عبور",
    modal_pass_ph: "رمز عبور...",
    modal_gen: "⚡ تولید رمز قوی",
    modal_cat: "دسته‌بندی",
    modal_cat_ph: "مثلاً توسعه",
    modal_note: "یادداشت",
    btn_cancel: "انصراف",
    btn_save: "ذخیره",
    msg_vault_init: "گاوصندوق راه‌اندازی شد",
    msg_wrong_master: "رمز عبور اصلی اشتباه است",
    msg_locked: "گاوصندوق قفل شد",
    msg_copied: "رمز کپی شد",
    msg_copy_fail: "کپی ناموفق بود",
    msg_deleted: "حذف شد",
    msg_saved: "ذخیره شد",
    msg_updated: "به‌روزرسانی شد",
    msg_req_fields: "نام سایت و رمز عبور الزامی است",
    msg_master_changed: "رمز عبور اصلی تغییر کرد",
    msg_short: "رمز عبور خیلی کوتاه است",
    msg_mismatch: "رمزها یکسان نیستند",
    msg_backup_path: "مسیر پشتیبان را وارد کنید",
    msg_backup_exported: "پشتیبان صادر شد",
    msg_backup_imported: "پشتیبان وارد شد",
    msg_import_master: "رمز عبور اصلی فایل پشتیبان را وارد کنید:",
    msg_delete_confirm: "این رمز حذف شود؟",
    msg_empty_list: "هنوز رمزی ندارید — اولین رمز را اضافه کنید",
    msg_no_results: "نتیجه‌ای یافت نشد",
    msg_checking: "⏳ در حال بررسی به‌روزرسانی...",
    msg_uptodate: "✅ شما از آخرین نسخه استفاده می‌کنید",
    msg_update_available: "✨ به‌روزرسانی موجود است — برای دانلود کلیک کنید",
    update_check_btn: "در حال بررسی...",
    update_check_btn_normal: "بررسی به‌روزرسانی",
    cat_general: "عمومی",
    stat_avg: "کلی"
  }
};

function t(key) {
  return (I18N[currentLang] && I18N[currentLang][key]) || I18N.en[key] || key;
}

function applyLang() {
  try {
    const html = document.documentElement;
    html.lang = currentLang;
    html.dir = currentLang === 'fa' ? 'rtl' : 'ltr';
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.getAttribute('data-i18n');
      const val = t(key);
      if (val) el.textContent = val;
    });
    document.querySelectorAll('[data-i18n-ph]').forEach(el => {
      const key = el.getAttribute('data-i18n-ph');
      const val = t(key);
      if (val) el.placeholder = val;
    });
    const le = document.getElementById('langEn');
    const lf = document.getElementById('langFa');
    if (le) le.style.borderColor = currentLang === 'en' ? 'rgba(139,92,246,.6)' : 'rgba(255,255,255,.08)';
    if (lf) lf.style.borderColor = currentLang === 'fa' ? 'rgba(139,92,246,.6)' : 'rgba(255,255,255,.08)';
  } catch(e) { console.error('applyLang', e); }
}

function setLang(lang) {
  currentLang = lang;
  try { localStorage.setItem('mp_lang', lang); } catch(e) {}
  applyLang();
  render();
}

function toast(msg, type) {
  try {
    const tEl = document.getElementById('toast');
    if (!tEl) return;
    tEl.textContent = msg;
    tEl.className = 'toast show' + (type === 'error' ? ' error' : type === 'success' ? ' success' : '');
    clearTimeout(window._toastTimer);
    window._toastTimer = setTimeout(() => tEl.className = 'toast', 2400);
  } catch(e) { console.error('toast', e); }
}

function switchTab(name) {
  try {
    Object.values(VIEW_MAP).forEach(id => {
      const el = document.getElementById(id);
      if (el) el.classList.add('hidden');
    });
    const target = document.getElementById(VIEW_MAP[name]);
    if (target) target.classList.remove('hidden');
    document.querySelectorAll('.tab').forEach(tab => {
      tab.classList.toggle('active', tab.dataset.tab === name);
    });
    if (name === 'generator') genPassword();
  } catch(e) { console.error('switchTab', e); }
}

function showScreen(id) {
  ['setupPage', 'loginPage', 'appPage'].forEach(s => {
    const el = document.getElementById(s);
    if (el) el.classList.add('hidden');
  });
  const target = document.getElementById(id);
  if (target) target.classList.remove('hidden');
}

async function setupMaster() {
  const p1 = document.getElementById('setupPass').value;
  const p2 = document.getElementById('setupPass2').value;
  const err = document.getElementById('setupError');
  err.textContent = '';
  if (p1.length < 6) { err.textContent = t('msg_short'); return; }
  if (p1 !== p2) { err.textContent = t('msg_mismatch'); return; }
  document.getElementById('setupBtn').disabled = true;
  const res = await window.pywebview.api.setup(p1);
  document.getElementById('setupBtn').disabled = false;
  if (!res.ok) { err.textContent = res.error; return; }
  showScreen('loginPage');
  document.getElementById('loginPass').focus();
  toast(t('msg_vault_init'), 'success');
}

async function login() {
  const p = document.getElementById('loginPass').value;
  const err = document.getElementById('loginError');
  err.textContent = '';
  document.getElementById('loginBtn').disabled = true;
  const res = await window.pywebview.api.login(p);
  document.getElementById('loginBtn').disabled = false;
  if (!res.ok) { err.textContent = t('msg_wrong_master'); return; }
  items = res.items || [];
  showScreen('appPage');
  switchTab('vault');
  render();
}

async function logout() {
  try { await window.pywebview.api.logout(); } catch(e) {}
  items = [];
  showScreen('loginPage');
  const lp = document.getElementById('loginPass');
  if (lp) lp.value = '';
  const le = document.getElementById('loginError');
  if (le) le.textContent = '';
  switchTab('vault');
  toast(t('msg_locked'));
}

function strengthOf(p) {
  let s = 0;
  if (p.length >= 8) s += 30;
  if (p.length >= 12) s += 20;
  if (/[A-Z]/.test(p)) s += 15;
  if (/[a-z]/.test(p)) s += 15;
  if (/[0-9]/.test(p)) s += 10;
  if (/[^A-Za-z0-9]/.test(p)) s += 10;
  return Math.min(s, 100);
}
function cls(s) { return s > 80 ? '' : s > 50 ? 'medium' : 'weak'; }
function iconFor(site) {
  const s = (site || '').toLowerCase();
  if (s.includes('git')) return '🐙';
  if (s.includes('mail') || s.includes('gmail')) return '📧';
  if (s.includes('bank')) return '🏦';
  if (s.includes('telegram') || s.includes('tg')) return '💬';
  if (s.includes('steam') || s.includes('game')) return '🎮';
  if (s.includes('shop') || s.includes('digi')) return '🛒';
  if (s.includes('facebook') || s.includes('insta')) return '📱';
  return '🌐';
}

function render() {
  try {
    const searchEl = document.getElementById('search');
    const q = searchEl ? searchEl.value.trim().toLowerCase() : '';
    const list = document.getElementById('list');
    if (!list) return;
    list.innerHTML = '';
    const filtered = items.filter(i =>
      !q || (i.site || '').toLowerCase().includes(q) ||
      (i.user || '').toLowerCase().includes(q) ||
      (i.cat || '').toLowerCase().includes(q)
    );
    if (filtered.length === 0) {
      list.innerHTML = `<div class="empty"><div class="big">🔐</div>${items.length === 0 ? t('msg_empty_list') : t('msg_no_results')}</div>`;
    } else {
      filtered.forEach((i, n) => {
        const idx = items.indexOf(i);
        const s = strengthOf(i.pass || '');
        const card = document.createElement('div');
        card.className = 'cred-card ' + cls(s);
        card.style.animationDelay = (n * 0.04) + 's';
        card.innerHTML = `
          <div class="cred-head">
            <div class="cred-icon">${iconFor(i.site)}</div>
            <div class="cred-name">
              <h5>${escapeHtml(i.site)}</h5>
              <div class="cat">${escapeHtml(i.cat || t('cat_general'))}</div>
            </div>
          </div>
          <div class="cred-field"><span class="lbl">${t('modal_user')}</span><span class="val">${escapeHtml(i.user || '—')}</span></div>
          <div class="cred-field"><span class="lbl">${t('modal_pass')}</span><span class="val pass">••••••••••</span></div>
          ${i.note ? `<div class="cred-field"><span class="lbl">${t('modal_note')}</span><span class="val">${escapeHtml(i.note)}</span></div>` : ''}
          <div class="cred-actions">
            <button onclick="copyPass(${idx})">${currentLang === 'fa' ? 'کپی' : 'Copy'}</button>
            <button onclick="showPassword(${idx})">${currentLang === 'fa' ? 'نمایش' : 'Show'}</button>
            <button onclick="editItem(${idx})">${currentLang === 'fa' ? 'ویرایش' : 'Edit'}</button>
            <button class="del" onclick="removeItem(${idx})">${currentLang === 'fa' ? 'حذف' : 'Del'}</button>
          </div>`;
        list.appendChild(card);
      });
    }
    const scores = items.map(i => strengthOf(i.pass || ''));
    const strong = scores.filter(s => s > 80).length;
    const weak = scores.filter(s => s <= 50).length;
    const avg = scores.length ? Math.round(scores.reduce((a, b) => a + b, 0) / scores.length) : 0;
    setText('infoTotal', items.length);
    setText('miniStrong', strong);
    setText('miniWeak', weak);
    setText('gaugeNum', avg + '%');
    const arc = document.getElementById('gaugeArc');
    if (arc) arc.style.strokeDashoffset = 490 - (490 * avg / 100);
  } catch(e) { console.error('render', e); }
}

function setText(id, val) {
  const el = document.getElementById(id);
  if (el) el.textContent = val;
}

function escapeHtml(s) {
  return String(s || '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

async function copyPass(idx) {
  const res = await window.pywebview.api.copy_to_clipboard(items[idx].pass);
  toast(res.ok ? t('msg_copied') : t('msg_copy_fail'), res.ok ? 'success' : 'error');
}

function showPassword(idx) {
  alert((currentLang === 'fa' ? 'رمز عبور ' : 'Password for ') + items[idx].site + ':\n\n' + items[idx].pass);
}

async function removeItem(idx) {
  if (!confirm(t('msg_delete_confirm'))) return;
  const res = await window.pywebview.api.remove_item(idx);
  if (res.ok) { items.splice(idx, 1); render(); toast(t('msg_deleted'), 'success'); }
}

function openAdd() {
  editIndex = -1;
  document.getElementById('modalTitle').textContent = t('modal_new');
  ['fSite', 'fUser', 'fPass', 'fCat', 'fNote'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.value = '';
  });
  document.getElementById('fPass').type = 'password';
  showPass = false;
  updateStrength();
  document.getElementById('addModal').classList.add('show');
  setTimeout(() => document.getElementById('fSite').focus(), 100);
}

function editItem(idx) {
  editIndex = idx;
  const i = items[idx];
  document.getElementById('modalTitle').textContent = t('modal_edit');
  document.getElementById('fSite').value = i.site || '';
  document.getElementById('fUser').value = i.user || '';
  document.getElementById('fPass').value = i.pass || '';
  document.getElementById('fCat').value = i.cat || '';
  document.getElementById('fNote').value = i.note || '';
  document.getElementById('fPass').type = 'password';
  showPass = false;
  updateStrength();
  document.getElementById('addModal').classList.add('show');
}

function closeAdd() { document.getElementById('addModal').classList.remove('show'); }
function togglePass() { showPass = !showPass; document.getElementById('fPass').type = showPass ? 'text' : 'password'; }
function updateStrength() {
  const s = strengthOf(document.getElementById('fPass').value);
  const fill = document.getElementById('strengthFill');
  if (fill) {
    fill.style.width = s + '%';
    fill.style.background = s > 80 ? '#2de2a6' : s > 50 ? '#f59e0b' : '#ef4444';
  }
}

function generatePass() {
  const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789!@#$%^&*';
  let out = '';
  for (let i = 0; i < 20; i++) out += chars[Math.floor(Math.random() * chars.length)];
  document.getElementById('fPass').value = out;
  document.getElementById('fPass').type = 'text';
  showPass = true;
  updateStrength();
}

async function savePassword() {
  const site = document.getElementById('fSite').value.trim();
  const user = document.getElementById('fUser').value.trim();
  const pass = document.getElementById('fPass').value;
  const cat = document.getElementById('fCat').value.trim();
  const note = document.getElementById('fNote').value.trim();
  if (!site || !pass) { toast(t('msg_req_fields'), 'error'); return; }
  const item = { site, user, pass, cat, note };
  if (editIndex >= 0) {
    const res = await window.pywebview.api.update_item(editIndex, item);
    if (!res.ok) { toast('Error: ' + res.error, 'error'); return; }
    items[editIndex] = item;
    toast(t('msg_updated'), 'success');
  } else {
    const res = await window.pywebview.api.add_item(item);
    if (!res.ok) { toast('Error: ' + res.error, 'error'); return; }
    items.unshift(item);
    toast(t('msg_saved'), 'success');
  }
  closeAdd();
  render();
}

function genPassword() {
  const len = parseInt(document.getElementById('genLen').value) || 20;
  const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789!@#$%^&*';
  let out = '';
  for (let i = 0; i < len; i++) out += chars[Math.floor(Math.random() * chars.length)];
  document.getElementById('genOut').value = out;
}

function copyGen() {
  const v = document.getElementById('genOut').value;
  if (!v) return;
  navigator.clipboard.writeText(v).then(() => toast(t('msg_copied'), 'success'));
}

async function changeMaster() {
  const old = document.getElementById('oldMaster').value;
  const n1 = document.getElementById('newMaster').value;
  const n2 = document.getElementById('newMaster2').value;
  if (n1.length < 6) { toast(t('msg_short'), 'error'); return; }
  if (n1 !== n2) { toast(t('msg_mismatch'), 'error'); return; }
  const res = await window.pywebview.api.change_master(old, n1);
  if (!res.ok) { toast(res.error, 'error'); return; }
  document.getElementById('oldMaster').value = '';
  document.getElementById('newMaster').value = '';
  document.getElementById('newMaster2').value = '';
  toast(t('msg_master_changed'), 'success');
}

async function exportBackup() {
  const path = document.getElementById('backupPath').value.trim();
  if (!path) { toast(t('msg_backup_path'), 'error'); return; }
  const res = await window.pywebview.api.export_backup(path);
  toast(res.ok ? t('msg_backup_exported') : 'Error: ' + res.error, res.ok ? 'success' : 'error');
}

async function importBackup() {
  const path = document.getElementById('backupPath').value.trim();
  if (!path) { toast(t('msg_backup_path'), 'error'); return; }
  const master = prompt(t('msg_import_master'));
  if (!master) return;
  const res = await window.pywebview.api.import_backup(path, master);
  if (!res.ok) { toast(res.error, 'error'); return; }
  items = res.items || [];
  render();
  toast(t('msg_backup_imported'), 'success');
}

async function checkUpdate() {
  const btn = document.getElementById('checkUpdateBtn');
  const status = document.getElementById('updateStatus');
  const latestEl = document.getElementById('latestVersion');
  btn.disabled = true;
  btn.textContent = t('update_check_btn');
  status.className = 'update-status checking';
  status.textContent = t('msg_checking');
  try {
    const res = await window.pywebview.api.check_update();
    if (!res.ok) {
      status.className = 'update-status error';
      status.textContent = '❌ ' + res.error;
    } else {
      latestEl.textContent = 'v' + res.latest;
      if (res.has_update) {
        status.className = 'update-status available';
        status.textContent = t('msg_update_available') + ' (v' + res.latest + ')';
        if (res.url) {
          status.style.cursor = 'pointer';
          status.onclick = () => window.pywebview.api.open_url(res.url);
        }
      } else {
        status.className = 'update-status current';
        status.textContent = t('msg_uptodate');
      }
    }
  } catch (e) {
    status.className = 'update-status error';
    status.textContent = '❌ ' + e.message;
  }
  btn.disabled = false;
  btn.textContent = t('update_check_btn_normal');
}

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeAdd();
  if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
    e.preventDefault();
    const s = document.getElementById('search');
    if (s && !document.getElementById('vaultView').classList.contains('hidden')) s.focus();
  }
});

async function init() {
  try {
    applyLang();
    const api = window.pywebview && window.pywebview.api;
    if (!api) {
      showScreen('setupPage');
      return;
    }
    try {
      const info = await api.get_version();
      if (info && info.version) {
        const cv = document.getElementById('currentVersion');
        if (cv) cv.textContent = 'v' + info.version;
      }
    } catch(e) {}
    let has = false;
    try { has = await api.has_vault(); } catch(e) {}
    if (has) {
      showScreen('loginPage');
      const lp = document.getElementById('loginPass');
      if (lp) lp.focus();
    } else {
      showScreen('setupPage');
      const sp = document.getElementById('setupPass');
      if (sp) sp.focus();
    }
  } catch(e) {
    console.error('init', e);
    showScreen('setupPage');
  }
}

window.addEventListener('pywebviewready', init);
setTimeout(() => {
  if (document.getElementById('setupPage').classList.contains('hidden') &&
      document.getElementById('loginPage').classList.contains('hidden') &&
      document.getElementById('appPage').classList.contains('hidden')) {
    init();
  }
}, 1500);
</script>
</body>
</html>
"""


if __name__ == "__main__":
    api = Api()
    webview.create_window(
        "Master Password",
        html=HTML,
        js_api=api,
        width=1280,
        height=820,
        min_size=(950, 650),
        background_color="#06060a",
    )
    webview.start()