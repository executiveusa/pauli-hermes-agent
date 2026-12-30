#!/usr/bin/env python3
"""HERM Bridge — one front door for Dots, Duet and Instinct (stdlib only).

  POST /v1/intake            entry points hand work here (never execute)
  GET  /v1/events?job=ID     SSE: progress/result/error pushed back to the entry point
  POST /v1/report            fleet members report progress/result/error
  POST /v1/approve           OWNER KEY ONLY — grants a RED job
  GET  /v1/jobs/ID           job state
  GET  /v1/map               returns docs/SYSTEM_MAP.md (agents read this)
  GET  /healthz

Auth: header `X-Entry-Token` (per entry point) for intake/events/map;
      header `X-Owner-Key` for /v1/approve ONLY; header `X-Fleet-Token` for /v1/report.
Tokens come from env: HERM_TOKEN_DOTS, HERM_TOKEN_DUET, HERM_TOKEN_INSTINCT,
HERM_OWNER_KEY, HERM_FLEET_TOKEN. Missing token => that caller is disabled (fail closed).
Dispatch targets come from env (see ROUTES). Unset target => job parks as `queued`, never silently dropped.
Audit: structural metadata only in HERM_STATE_DIR/herm_audit.jsonl. Dispatch off by default, and only authenticated GREEN work covered by the verified work receipt adapter. Other lanes park.
"""
from __future__ import annotations

import hmac
import json
import os
import pathlib
import queue
import re
import secrets
import urllib.parse
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = pathlib.Path(__file__).resolve().parent
STATE_DIR = pathlib.Path(os.environ.get("HERM_STATE_DIR", str(ROOT)))
AUDIT = STATE_DIR / "herm_audit.jsonl"
MAP_FILE = ROOT / "docs" / "SYSTEM_MAP.md"
if not MAP_FILE.is_file():
    MAP_FILE = ROOT.parent.parent / "docs" / "SYSTEM_MAP.md"
BIND = "127.0.0.1"
DISPATCH_ENABLED = os.environ.get("HERM_DISPATCH_ENABLED", "false").lower() == "true"
MAX_BODY = 65536
PORT = int(os.environ.get("HERM_BRIDGE_PORT", "8650"))

ENTRY = {
    "dots": os.environ.get("HERM_TOKEN_DOTS", ""),
    "duet": os.environ.get("HERM_TOKEN_DUET", ""),
    "instinct": os.environ.get("HERM_TOKEN_INSTINCT", ""),
}
OWNER_KEY = os.environ.get("HERM_OWNER_KEY", "")
FLEET_TOKEN = os.environ.get("HERM_FLEET_TOKEN", "")

# lane -> (env var holding the dispatch URL, path). Each target receives the envelope as JSON POST.
ROUTES = {
    "video":  ("HERM_TARGET_BARS",      "/api/herm/job"),     # BARS Studio :4730
    "music":  ("HERM_TARGET_TRAILMIXX", "/api/command"),      # Trail Mixx :8080 (expects {"text":...})
    "social": ("HERM_TARGET_POSTIZ",    "/api/public/v1/posts"),
    "code":   ("HERM_TARGET_CODEDEN",   "/api/jobs"),
    "deploy": ("HERM_TARGET_COOLIFY",   "/api/v1/deploy"),
    "ops":    ("HERM_TARGET_RAINIER",   "/v1/ops"),           # Rainier gateway :8645
    "work":   ("HERM_TARGET_STARNET",   "/v1/heisenberg/tasks"),  # StarNet gateway (starnet_gateway.py); needs HERM_TARGET_STARNET_AUTH="Bearer ..."
    "bots":   ("HERM_TARGET_MAUSBOT",   "/api/jobs"),
    "memory": ("HERM_TARGET_AWARENESS", "/v1/memory"),
}

LANE_RULES = [  # first match wins; order matters
    ("deploy", r"\b(deploy|ship|rollback|restart|coolify|release)\b"),
    ("code",   r"\b(fix|refactor|pull request|\bpr\b|bug|implement|codeden|build (a|the) (feature|app))\b"),
    ("social", r"\b(post|schedule|caption|instagram|tiktok|postiz|social drop)\b"),
    ("video",  r"\b(reel|clip|edit|render|shorts|video|faceless|montage|yappyverse)\b"),
    ("music",  r"\b(play|playlist|song|soundtrack|trail mix|music|beat)\b"),
    ("bots",   r"\b(maus|bot fleet|telegram bot|discord bot)\b"),
    ("work",   r"\b(research|offer|funnel|brand|growth|campaign|heisenberg|starnet)\b"),
    ("ops",    r"\b(server|docker|disk|logs|uptime|status of)\b"),
    ("memory", r"\b(remember|what did we decide|recall)\b"),
]

RED_WORDS = r"\b(deploy|ship|release|rollback|restart|delete|drop table|rm -rf|force push|spend|purchase|pay|dm|message (all|everyone)|change auth|rotate|pi 5433|production)\b"
YELLOW_LANES = {"social", "code", "ops", "bots"}
YELLOW_WRITE_WORDS = r"\b(publish|send|post|schedule|push|write|open (a )?pr|restart|upload|connect|update)\b"

JOBS: dict[str, dict] = {}
SUBS: dict[str, list[queue.Queue]] = {}
LOCK = threading.Lock()
IDEMPOTENCY: dict[tuple[str, str], str] = {}
MAX_JOBS = 1000


def classify(text: str, hinted_lane: str | None) -> tuple[str, str]:
    low = text.lower()
    detected = next((ln for ln, pat in LANE_RULES if re.search(pat, low)), None)
    lane = detected or (hinted_lane if isinstance(hinted_lane, str) and hinted_lane in ROUTES else None) or "work"  # unknown intent: StarNet/Heisenberg triages (safe, non-executing)
    if detected == "deploy" or lane == "deploy" or re.search(RED_WORDS, low):
        risk = "RED"
    elif re.search(YELLOW_WRITE_WORDS, low):
        risk = "YELLOW"
    else:
        risk = "GREEN"
    return lane, risk


def redact(value):
    known = [v for v in (*ENTRY.values(), OWNER_KEY, FLEET_TOKEN) if v]
    for name, _ in ROUTES.values():
        auth = os.environ.get(name + "_AUTH", "")
        if auth:
            known.extend([auth, auth.removeprefix("Bearer ")])
    if isinstance(value, str):
        for secret in sorted(set(known), key=len, reverse=True):
            if secret:
                value = value.replace(secret, "[REDACTED]")
        return value
    if isinstance(value, dict):
        return {redact(str(k)): redact(v) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v) for v in value]
    return value


def audit(event: dict) -> None:
    # Structural receipt only; never persist arbitrary task/report content.
    safe = {k: event[k] for k in ("kind", "job", "ts") if k in event}
    with LOCK:
        with AUDIT.open("a", encoding="utf-8") as f:
            f.write(json.dumps(redact(safe), ensure_ascii=False) + "\n")


def publish(job_id: str, event: dict) -> None:
    job = JOBS.get(job_id)
    origin = job["from"] if job else None
    event = redact({**event, "job": job_id, "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    audit(event)
    with LOCK:
        queues = list(SUBS.get(job_id, [])) + list(SUBS.get(f"origin:{origin}", []))
    for q in queues:
        try:
            q.put_nowait(event)
        except queue.Full:
            pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


def _target_request(base, path, auth, job_id, method, body=None):
    parsed = urllib.parse.urlsplit(base)
    if (parsed.scheme != "http" or parsed.hostname != "127.0.0.1"
            or parsed.username or parsed.password or parsed.query or parsed.fragment
            or parsed.path not in ("", "/") or parsed.port is None):
        raise ValueError("invalid loopback target")
    req = urllib.request.Request(base + path,
        data=json.dumps(body).encode("utf-8") if body is not None else None,
        headers={"Authorization":auth, "Content-Type":"application/json", "X-Herm-Job":job_id},
        method=method)
    with OPENER.open(req, timeout=20) as r:
        raw = r.read(MAX_BODY + 1)
        if len(raw) > MAX_BODY:
            raise ValueError("oversized target response")
        return r.status, json.loads(raw.decode("utf-8"))


def dispatch(job: dict) -> None:
    env_name, path = ROUTES[job["lane"]]
    base = os.environ.get(env_name, "").rstrip("/")
    auth = os.environ.get(env_name + "_AUTH", "")
    # Safe default: intake-only. Only work has a reviewed asynchronous contract.
    # All writes, including direct Postiz, remain parked pending scoped authority enrollment.
    if not DISPATCH_ENABLED or job["lane"] != "work" or job["risk"] != "GREEN" or not job.get("idempotency_key") or not base or not auth:
        job["state"] = "queued"
        publish(job["id"], {"kind":"progress","text":"Job parked: no enabled verified authenticated work target."})
        return
    job["state"] = "running"
    publish(job["id"], {"kind":"progress","text":"Dispatched to work target."})
    body = {"task":job["text"], "context":{"herm_job":job["id"], "from":job["from"], "risk":job["risk"]}}
    try:
        code, receipt = _target_request(base, path, auth, job["id"], "POST", body)
        task_id = receipt.get("task_id", receipt.get("id")) if isinstance(receipt, dict) else None
        if code != 202 or not isinstance(task_id, str) or not re.fullmatch(r"heis-[a-f0-9]{24}", task_id):
            raise ValueError("unverified upstream receipt")
        job["state"] = "dispatched"
        job["upstream_task_id"] = task_id
        publish(job["id"], {"kind":"progress","text":"Target accepted (HTTP 202).","payload":{"task_id":task_id}})
        deadline = time.monotonic() + 120
        while time.monotonic() < deadline:
            _, result = _target_request(base, "/v1/heisenberg/tasks/" + task_id, auth, job["id"], "GET")
            if not isinstance(result, dict) or result.get("task_id", result.get("id")) != task_id:
                raise ValueError("receipt identity")
            if result.get("status") == "completed":
                job["state"] = "done"
                job["result"] = redact(str(result.get("result", ""))[:2000])
                publish(job["id"], {"kind":"result","text":job["result"],"payload":{"task_id":task_id}})
                return
            if result.get("status") == "failed":
                job["state"] = "error"
                publish(job["id"], {"kind":"error","text":"Upstream task failed","payload":{"task_id":task_id}})
                return
            time.sleep(2)
        job["state"] = "reconcile"
        publish(job["id"], {"kind":"error","text":"Result unconfirmed; reconcile existing task, never blindly resubmit.","payload":{"task_id":task_id}})
    except urllib.error.HTTPError as e:
        job["state"] = "reconcile"
        publish(job["id"], {"kind":"error","text":f"Target HTTP {e.code}; do not resubmit without reconciliation."})
    except Exception:
        job["state"] = "reconcile"
        publish(job["id"], {"kind":"error","text":"Target receipt unavailable; do not resubmit without reconciliation."})


def new_job(origin: str, text: str, hinted_lane: str | None, payload: dict, idem: str = "") -> dict:
    lane, risk = classify(text, hinted_lane)
    with LOCK:
        if idem and (origin, idem) in IDEMPOTENCY:
            job = JOBS[IDEMPOTENCY[(origin, idem)]]
            if job["text"] != text or job["lane"] != lane or job["envelope"]["payload"] != payload:
                raise ValueError("idempotency key conflict")
            return job
        if len(JOBS) >= MAX_JOBS:
            raise OverflowError("job limit")
        jid = "job_" + secrets.token_hex(16)
        envelope = {"id":jid, "parent_id":None, "from":origin, "to":"herm", "kind":"assign",
                    "text":text, "lane":lane, "risk":risk, "needs_approval":risk != "GREEN", "payload":payload}
        job = {"id":jid, "from":origin, "text":text, "lane":lane, "risk":risk, "idempotency_key":idem,
               "state":"awaiting_approval" if risk != "GREEN" else "accepted", "envelope":envelope}
        JOBS[jid] = job
        if idem:
            IDEMPOTENCY[(origin, idem)] = jid
    publish(jid, {"kind":"intake", "text":f"Accepted: lane={lane} risk={risk}", "payload":{"lane":lane,"risk":risk}})
    if risk != "GREEN":
        publish(jid, {"kind":"approval_request","text":"Write/RED job requires owner key. Entry points cannot approve."})
    else:
        threading.Thread(target=dispatch, args=(job,), daemon=True).start()
    return job

def _eq(a: str, b: str) -> bool:
    return bool(a) and bool(b) and hmac.compare_digest(a.encode("utf-8"), b.encode("utf-8"))


class H(BaseHTTPRequestHandler):
    server_version = "HermBridge/1"

    def _json(self, code: int, obj: dict) -> None:
        raw = json.dumps(redact(obj)).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _body(self) -> dict:
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n < 0 or n > MAX_BODY:
                return {}
            data = json.loads(self.rfile.read(n).decode("utf-8")) if n else {}
            return redact(data) if isinstance(data, dict) else {}
        except Exception:
            return {}

    def _entry(self) -> str | None:
        tok = self.headers.get("X-Entry-Token", "")
        for name, expected in ENTRY.items():
            if _eq(tok, expected):
                return name
        return None

    def do_GET(self) -> None:
        path, _, qs = self.path.partition("?")
        if path == "/healthz":
            return self._json(200, {"ok": True, "entry_points_enabled": [k for k, v in ENTRY.items() if v],
                                    "owner_key_set": bool(OWNER_KEY), "lanes": list(ROUTES)})
        if path == "/v1/map":
            if not self._entry():
                return self._json(401, {"error":"bad or missing X-Entry-Token"})
            if not MAP_FILE.exists():
                return self._json(404, {"error": "SYSTEM_MAP.md missing"})
            raw = MAP_FILE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            return self.wfile.write(raw)
        who = self._entry()
        if not who:
            return self._json(401, {"error": "bad or missing X-Entry-Token"})
        if path.startswith("/v1/jobs/"):
            job = JOBS.get(path.rsplit("/", 1)[-1])
            if not job or job["from"] != who:
                return self._json(404, {"error": "not found"})
            return self._json(200, {k: v for k, v in job.items() if k != "envelope"})
        if path == "/v1/events":
            query = urllib.parse.parse_qs(qs, keep_blank_values=True)
            want = query.get("job", [None])[0]
            q: queue.Queue = queue.Queue(maxsize=128)
            key = want if want is not None else f"origin:{who}"
            with LOCK:
                if want is not None and (not JOBS.get(want) or JOBS[want]["from"] != who):
                    return self._json(404, {"error":"not found"})
                if sum(len(v) for v in SUBS.values()) >= 32:
                    return self._json(429, {"error":"subscriber limit"})
                SUBS.setdefault(key, []).append(q)
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            try:
                while True:
                    try:
                        ev = q.get(timeout=15)
                        self.wfile.write(f"event: {ev['kind']}\ndata: {json.dumps(ev)}\n\n".encode("utf-8"))
                    except queue.Empty:
                        self.wfile.write(b": keepalive\n\n")
                    self.wfile.flush()
            except Exception:
                pass
            finally:
                with LOCK:
                    if q in SUBS.get(key, []):
                        SUBS[key].remove(q)
                    if not SUBS.get(key):
                        SUBS.pop(key, None)
            return
        self._json(404, {"error": "not found"})

    def do_POST(self) -> None:
        path = self.path.split("?", 1)[0]
        if path == "/v1/intake":
            who = self._entry()
            if not who:
                return self._json(401, {"error": "bad or missing X-Entry-Token"})
            body = self._body()
            raw_text = body.get("text", "")
            text = raw_text.strip()[:4000] if isinstance(raw_text, str) else ""
            if not text:
                return self._json(400, {"error": 'send {"text": "..."}'})
            payload = body.get("payload") or {}
            if not isinstance(payload, dict):
                return self._json(400, {"error":"payload must be object"})
            idem = body.get("idempotency_key", "")
            if not isinstance(idem, str) or len(idem) > 128:
                return self._json(400, {"error":"bad idempotency key"})
            try:
                job = new_job(who, text, body.get("lane"), payload, idem)
            except ValueError:
                return self._json(409, {"error":"idempotency key conflict"})
            except OverflowError:
                return self._json(429, {"error":"job limit; reconcile pending work"})
            return self._json(202, {"id": job["id"], "lane": job["lane"], "risk": job["risk"], "state": job["state"]})
        if path == "/v1/report":
            if not _eq(self.headers.get("X-Fleet-Token", ""), FLEET_TOKEN):
                return self._json(401, {"error": "bad or missing X-Fleet-Token"})
            body = self._body()
            jid = str(body.get("job", ""))
            with LOCK:
                if jid not in JOBS:
                    return self._json(404, {"error":"unknown job"})
                # Future fleet adapters need job-scoped identity. Work receipt polling is authoritative.
                if JOBS[jid]["state"] not in ("running", "dispatched") or JOBS[jid]["lane"] == "work":
                    return self._json(409, {"error":"job not eligible for fleet report"})
                kind = body.get("kind") if body.get("kind") in ("progress", "result", "error") else "progress"
                if kind in ("result", "error"):
                    JOBS[jid]["state"] = "done" if kind == "result" else "error"
            publish(jid, {"kind": kind, "text": str(body.get("text", ""))[:2000], "payload": body.get("payload") or {}})
            return self._json(200, {"ok": True})
        if path == "/v1/approve":
            # Owner key ONLY. Entry tokens are deliberately rejected here.
            if not _eq(self.headers.get("X-Owner-Key", ""), OWNER_KEY):
                return self._json(401, {"error": "owner key required"})
            body = self._body()
            with LOCK:
                job = JOBS.get(str(body.get("job", "")))
                if not job or job["state"] != "awaiting_approval":
                    return self._json(404, {"error":"no job awaiting approval"})
                job["state"] = "accepted"
            publish(job["id"], {"kind": "approval_grant", "text": "Owner approved."})
            threading.Thread(target=dispatch, args=(job,), daemon=True).start()
            return self._json(200, {"ok": True, "id": job["id"]})
        self._json(404, {"error": "not found"})

    def log_message(self, fmt, *args):  # no request-line logging: URLs/headers never printed
        pass


if __name__ == "__main__":
    print(f"HERM Bridge on {BIND}:{PORT} | entry enabled: {[k for k, v in ENTRY.items() if v]} | owner key set: {bool(OWNER_KEY)}")
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    ThreadingHTTPServer((BIND, PORT), H).serve_forever()
