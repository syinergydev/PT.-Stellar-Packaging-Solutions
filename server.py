#!/usr/bin/env python3
"""
Local preview server with a working /api/quote endpoint.

    python server.py            # serves ./public on http://localhost:8000
    python server.py preview 8080

Submissions are validated exactly like the production PHP handler and written to ./outbox/
(one JSON file per enquiry + the uploaded artwork). Nothing is emailed from this server.
It exists so the form can be tested end to end without a mail server.
"""
import http.server, json, os, re, sys, secrets, datetime
from email import message_from_bytes
from email.policy import default

ROOT = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "public")
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
OUT = os.path.join(ROOT, "outbox")
MAX_MB = json.load(open(os.path.join(ROOT, "config.json")))["form"]["max_file_mb"]

def parse_multipart(ctype, body):
    msg = message_from_bytes(b"Content-Type: " + ctype.encode() + b"\r\nMIME-Version: 1.0\r\n\r\n" + body, policy=default)
    fields, files = {}, {}
    for part in msg.iter_parts():
        name = part.get_param("name", header="content-disposition")
        fn = part.get_filename()
        payload = part.get_payload(decode=True) or b""
        if fn:
            files[name] = (fn, payload)
        else:
            fields[name] = payload.decode("utf8", "replace")
    return fields, files

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=DIR, **k)

    def reply(self, code, obj):
        data = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

    def do_POST(self):
        if self.path.split("?")[0] != "/api/quote":
            return self.reply(404, {"ok": False, "error": "not found"})
        n = int(self.headers.get("Content-Length", 0))
        if n > (MAX_MB + 2) * 1024 * 1024:
            return self.reply(413, {"ok": False, "error": "too large"})
        fields, files = parse_multipart(self.headers.get("Content-Type", ""), self.rfile.read(n))
        if fields.get("website"):
            return self.reply(200, {"ok": True, "reference": "ok"})
        g = lambda k: (fields.get(k) or "").strip()
        digits = re.sub(r"\D", "", g("phone"))
        errs = []
        if len(g("name")) < 2: errs.append("name")
        if len(g("company")) < 2: errs.append("company")
        if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$", g("email")): errs.append("email")
        if not 8 <= len(digits) <= 15: errs.append("phone")
        if not g("category"): errs.append("category")
        if len(g("requirements")) < 10: errs.append("requirements")
        art = files.get("artwork")
        if art and art[0]:
            if not re.search(r"\.(pdf|ai|eps|psd|png|jpe?g|zip)$", art[0], re.I) or len(art[1]) > MAX_MB * 1048576:
                errs.append("artwork")
        if errs:
            return self.reply(422, {"ok": False, "error": "invalid: " + ",".join(errs)})
        ref = "SPS-%s-%s" % (datetime.date.today().strftime("%y%m%d"), secrets.token_hex(3).upper()[:5])
        os.makedirs(OUT, exist_ok=True)
        rec = {k: g(k) for k in ("name", "company", "email", "phone", "category", "quantity", "requirements", "message", "industry", "lang")}
        rec["reference"] = ref
        if art and art[0]:
            safe = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(art[0]))
            open(os.path.join(OUT, ref + "-" + safe), "wb").write(art[1]); rec["artwork"] = safe
        json.dump(rec, open(os.path.join(OUT, ref + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=2)
        self.reply(200, {"ok": True, "reference": ref})

    def send_error(self, code, message=None, explain=None):
        if code == 404 and os.path.exists(os.path.join(DIR, "404.html")) and self.command == "GET":
            data = open(os.path.join(DIR, "404.html"), "rb").read()
            self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data); return
        super().send_error(code, message, explain)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s\n" % (fmt % args))

if __name__ == "__main__":
    print("Serving %s on http://localhost:%d  (enquiries are saved to ./outbox)" % (DIR, PORT))
    http.server.ThreadingHTTPServer(("", PORT), H).serve_forever()
