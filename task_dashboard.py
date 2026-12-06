#!/usr/bin/env python3
"""Arabic, phone-friendly local dashboard for the Freedom System task desk.

Run: python task_dashboard.py
Security: binds to 127.0.0.1 only. It is not an internet-facing service.
"""
from __future__ import annotations
import json
import os
import hmac
import base64
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from task_desk import TaskDesk, DEFAULT_DB, STATUSES

HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", os.getenv("DASHBOARD_PORT", "8765")))
AUTH_USER = os.getenv("DASHBOARD_USER", "")
AUTH_PASSWORD = os.getenv("DASHBOARD_PASSWORD", "")

PAGE = """<!doctype html>
<html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>مكتب المهام</title>
<style>
*{box-sizing:border-box}body{font-family:system-ui,sans-serif;background:#f4f6f8;color:#18212b;margin:0;padding:18px}
main{max-width:760px;margin:auto}.box,.task{background:white;border:1px solid #e1e6eb;border-radius:14px;padding:16px;margin:12px 0}
h1{font-size:25px;margin:8px 0}p{color:#586575}.muted{font-size:13px;color:#687586}
input,textarea,select,button{font:inherit;width:100%;padding:12px;border:1px solid #cbd3dc;border-radius:9px;margin:6px 0}
button{background:#172b4d;color:white;border:0;font-weight:600}.row{display:flex;gap:8px}.row>*{flex:1}
.badge{font-size:12px;background:#edf2f7;padding:4px 8px;border-radius:20px}
</style>
<main><h1>مكتب المهام</h1><p>سجّل المهمة وتابع حالتها من هذه الصفحة.</p>
<section class="box"><h3>مهمة جديدة</h3><input id="title" placeholder="ما المهمة التي تريد إنجازها؟" maxlength="200">
<textarea id="desc" placeholder="تفاصيل إضافية (اختياري)" rows="3"></textarea>
<div class="row"><select id="priority"><option value="1">عاجلة</option><option value="2">عالية</option><option value="3" selected>عادية</option><option value="4">منخفضة</option><option value="5">لاحقاً</option></select><button onclick="addTask()">إضافة المهمة</button></div><div id="msg" class="muted"></div></section>
<section><h3>المهام</h3><div id="tasks">جارٍ التحميل…</div></section>
<p class="muted">هذه نسخة محلية تجريبية. البيانات محفوظة في قاعدة SQLite على الجهاز الذي يشغّل البرنامج. لا تضع كلمات مرور أو بيانات مالية أو وثائق شخصية.</p></main>
<script>
const labels={inbox:"الوارد",planned:"مخططة",in_progress:"قيد التنفيذ",blocked:"متوقفة",done:"مكتملة",cancelled:"ملغاة"};
async function api(path,opts={}){const r=await fetch(path,{headers:{"Content-Type":"application/json"},...opts});const d=await r.json();if(!r.ok)throw Error(d.error||"حدث خطأ");return d}
async function refresh(){try{const d=await api("/api/tasks");document.querySelector("#tasks").innerHTML=d.tasks.length?d.tasks.map(t=>'<article class="task"><b>#'+t.id+' — '+esc(t.title)+'</b><p>'+esc(t.description||"")+'</p><span class="badge">الأولوية '+t.priority+'</span><div class="row"><select id="s'+t.id+'">'+Object.entries(labels).map(([k,v])=>'<option value="'+k+'" '+(t.status===k?'selected':'')+'>'+v+'</option>').join("")+'</select><button onclick="changeStatus('+t.id+')">حفظ الحالة</button></div></article>').join(""):"لا توجد مهام بعد."}catch(e){document.querySelector("#tasks").textContent=e.message}}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
async function addTask(){const title=document.querySelector("#title").value.trim();if(!title){document.querySelector("#msg").textContent="اكتب عنوان المهمة أولاً.";return}try{await api("/api/tasks",{method:"POST",body:JSON.stringify({title,description:document.querySelector("#desc").value,priority:Number(document.querySelector("#priority").value)})});document.querySelector("#title").value="";document.querySelector("#desc").value="";document.querySelector("#msg").textContent="تمت إضافة المهمة.";refresh()}catch(e){document.querySelector("#msg").textContent=e.message}}
async function changeStatus(id){try{await api("/api/tasks/"+id,{method:"PATCH",body:JSON.stringify({status:document.querySelector("#s"+id).value})});refresh()}catch(e){alert(e.message)}}
refresh();
</script></html>"""


class Handler(BaseHTTPRequestHandler):
    def send_json(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length < 1 or length > 12000:
            raise ValueError("Invalid request size")
        data = json.loads(self.rfile.read(length))
        if not isinstance(data, dict):
            raise ValueError("JSON object required")
        return data

    def authorized(self):
        if urlparse(self.path).path == "/health":
            return True
        if not AUTH_USER or not AUTH_PASSWORD:
            return HOST == "127.0.0.1"
        supplied = self.headers.get("Authorization", "")
        if not supplied.startswith("Basic "):
            return False
        try:
            raw = base64.b64decode(supplied[6:], validate=True).decode("utf-8")
            user, password = raw.split(":", 1)
        except Exception:
            return False
        return hmac.compare_digest(user, AUTH_USER) and hmac.compare_digest(password, AUTH_PASSWORD)

    def guard(self):
        if self.authorized():
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Freedom System", charset="UTF-8"')
        self.send_header("Content-Length", "0")
        self.end_headers()
        return False

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/health":
            return self.send_json(200, {"status": "ok"})
        if not self.guard():
            return
        if path == "/":
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif path == "/api/tasks":
            with _desk() as desk:
                self.send_json(200, {"tasks": desk.list_tasks()})
        else:
            self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if not self.guard():
            return
        if urlparse(self.path).path != "/api/tasks":
            return self.send_json(404, {"error": "Not found"})
        try:
            data = self.read_json()
            with _desk() as desk:
                task_id = desk.add(str(data.get("title", "")), str(data.get("description", "")), int(data.get("priority", 3)))
            self.send_json(201, {"id": task_id})
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            self.send_json(400, {"error": str(exc)})

    def do_PATCH(self):
        if not self.guard():
            return
        parts = urlparse(self.path).path.strip("/").split("/")
        if len(parts) != 3 or parts[:2] != ["api", "tasks"]:
            return self.send_json(404, {"error": "Not found"})
        try:
            data = self.read_json()
            status = data.get("status")
            if status not in STATUSES:
                raise ValueError("حالة المهمة غير صحيحة")
            with _desk() as desk:
                desk.set_status(int(parts[2]), status)
            self.send_json(200, {"id": int(parts[2]), "status": status})
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            self.send_json(400, {"error": str(exc)})

    def log_message(self, *_args):
        return


class _desk:
    def __enter__(self):
        self.value = TaskDesk()
        return self.value
    def __exit__(self, *_args):
        self.value.close()


def main():
    if HOST != "127.0.0.1" and (not AUTH_USER or not AUTH_PASSWORD):
        raise SystemExit("DASHBOARD_USER and DASHBOARD_PASSWORD are required outside localhost")
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Local task dashboard: http://{HOST}:{PORT}", flush=True)
    print("Local-only; not accessible from the internet.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
