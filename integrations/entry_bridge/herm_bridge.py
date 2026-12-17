#!/usr/bin/env python3
"""HERM Bridge — one front door for Dots, Duet and Instinct (stdlib only).

  POST /v1/intake            entry points hand work here (never execute)
  GET  /v1/events?job=ID     SSE: progress/result/error pushed back to the entry point
  POST /v1/report            fleet members report progress/result/error
  POST /v1/approve           OWNER KEY ONLY — grants a RED job
  GET  /v1/jobs/ID           job state
  GET  /v1/map               returns docs/SYSTEM_MAP.md (agents read this)
  GET  /healthz

Auth: header `X-Entry-Token` (per entry point) for intake/events;
      header `X-Owner-Key` for /v1/approve ONLY; header `X-Fleet-Token` for /v1/report.
Tokens come from env: HERM_TOKEN_DOTS, HERM_TOKEN_DUET, HERM_TOKEN_INSTINCT,
HERM_OWNER_KEY, HERM_FLEET_TOKEN. Missing token => that caller is disabled (fail closed).
Dispatch targets come from env (see ROUTES). Unset target => job parks as `queued`, never silently dropped.
Never logs secrets. Audit log: herm_audit.jsonl.
"""
from __future__ import annotations

import hmac
import json
import os
import pathlib
import queue
import re
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = pathlib.Path(__file__).resolve().parent
AUDIT = ROOT / "herm_audit.jsonl"
MAP_FILE = ROOT / "docs" / "SYSTEM_MAP.md"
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

RED_WORDS = r"\b(deploy|delete|drop table|rm -rf|force push|spend|purchase|pay|dm |message (all|everyone)|change auth|rotate|pi 5433|production)\b"
YELLOW_LANES = {"social", "code", "ops", "bots"}
YELLOW_WRITE_WORDS = r"\b(publish|send|post|push|write|open (a )?pr|restart)\b"

JOBS: dict[str, dict] = {}
SUBS: dict[str, list[queue.Queue]] = {}
LOCK = threading.Lock()
SEQ = [0]


def classify(text: str, hinted_lane: str | None) -> tuple[str, str]:
    low = text.lower()
    lane = hinted_lane if hinted_lane in ROUTES else None
    if not lane:
        for ln, pat in LANE_RULES:
            if re.search(pat, low):
                lane = ln
                break
    lane = lane or "work"  # unknown intent: StarNet/Heisenberg triages (safe, non-executing)
    if lane == "deploy" or re.search(RED_WORDS, low):
        risk = "RED"
    elif lane in YELLOW_LANES and re.search(YELLOW_WRITE_WORDS, low):
        risk = "YELLOW"
    else:
        risk = "GREEN"
    return lane, risk


def audit(event: dict) -> None:
    with LOCK:
        with AUDIT.open("a", encoding="utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")


def publish(job_id: str, event: dict) -> None:
    job = JOBS.get(job_id)
    origin = job["from"] if job else None
    event = {**event, "job": job_id, "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    audit(event)
    for q in SUBS.get(job_id, []) + SUBS.get(f"origin:{origin}", []):
        q.put(event)


def dispatch(job: dict) -> None:
    env_name, path = ROUTES[job["lane"]]
    base = os.environ.get(env_name, "").rstrip("/")
    if not base:
        job["state"] = "queued"
        publish(job["id"], {"kind": "progress", "text": f"Lane '{job['lane']}' has no target configured ({env_name}); job parked, not dropped."})
        return
    job["state"] = "running"
    publish(job["id"], {"kind": "progress", "text": f"Dispatched to {job['lane']} target."})
    body = job["envelope"]
    if job["lane"] == "music":
        body = {"text": job["text"], "source": "herm"}
    elif job["lane"] == "work":  # matches HeisenbergTask in starnet_gateway.py: {task, context}
        body = {"task": job["text"], "context": {"herm_job": job["id"], "from": job["from"], "risk": job["risk"]}}
    req = urllib.request.Request(
        base + path,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "X-Herm-Job": job["id"],
                 **({"Authorization": os.environ.get(env_name + "_AUTH", "")} if os.environ.get(env_name + "_AUTH") else {})},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            raw = r.read().decode("utf-8", "replace")[:2000]
        job["state"] = "dispatched"
        publish(job["id"], {"kind": "progress", "text": f"Target accepted (HTTP {r.status}).", "payload": {"response": raw}})
    except urllib.error.HTTPError as e:
        job["state"] = "error"
        publish(job["id"], {"kind": "error", "text": f"Target HTTP {e.code}"})
    except Exception as e:
        job["state"] = "error"
        publish(job["id"], {"kind": "error", "text": f"Target unreachable: {type(e).__name__}"})


def new_job(origin: str, text: str, hinted_lane: str | None, payload: dict) -> dict:
    with LOCK:
        SEQ[0] += 1
        jid = f"job_{time.strftime('%Y%m%d')}_{SEQ[0]:04d}"
    lane, risk = classify(text, hinted_lane)
    envelope = {"id": jid, "parent_id": None, "from": origin, "to": "herm", "kind": "assign",
                "text": text, "lane": lane, "risk": risk, "needs_approval": risk == "RED", "payload": payload}
    job = {"id": jid, "from": origin, "text": text, "lane": lane, "risk": risk,
           "state": "awaiting_approval" if risk == "RED" else "accepted", "envelope": envelope}
    JOBS[jid] = job
    publish(jid, {"kind": "intake", "text": f"Accepted: lane={lane} risk={risk}", "payload": {"lane": lane, "risk": risk}})
    if risk == "RED":
        publish(jid, {"kind": "approval_request", "text": "RED job. Needs owner key. Entry points cannot approve."})
    else:
        threading.Thread(target=dispatch, args=(job,), daemon=True).start()
    return job


def _eq(a: str, b: str) -> bool:
    return bool(a) and bool(b) and hmac.compare_digest(a, b)


class H(BaseHTTPRequestHandler):
    server_version = "HermBridge/1"

    def _json(self, code: int, obj: dict) -> None:
        raw = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(n).decode("utf-8")) if n else {}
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
            want = dict(p.split("=", 1) for p in qs.split("&") if "=" in p).get("job")
            q: queue.Queue = queue.Queue()
            key = want or f"origin:{who}"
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
                SUBS.get(key, []).remove(q) if q in SUBS.get(key, []) else None
            return
        self._json(404, {"error": "not found"})

    def do_POST(self) -> None:
        path = self.path.split("?", 1)[0]
        body = self._body()
        if path == "/v1/intake":
            who = self._entry()
            if not who:
                return self._json(401, {"error": "bad or missing X-Entry-Token"})
            text = str(body.get("text", "")).strip()[:4000]
            if not text:
                return self._json(400, {"error": 'send {"text": "..."}'})
            job = new_job(who, text, body.get("lane"), body.get("payload") or {})
            return self._json(202, {"id": job["id"], "lane": job["lane"], "risk": job["risk"], "state": job["state"]})
        if path == "/v1/report":
            if not _eq(self.headers.get("X-Fleet-Token", ""), FLEET_TOKEN):
                return self._json(401, {"error": "bad or missing X-Fleet-Token"})
            jid = str(body.get("job", ""))
            if jid not in JOBS:
                return self._json(404, {"error": "unknown job"})
            kind = body.get("kind") if body.get("kind") in ("progress", "result", "error") else "progress"
            if kind in ("result", "error"):
                JOBS[jid]["state"] = "done" if kind == "result" else "error"
            publish(jid, {"kind": kind, "text": str(body.get("text", ""))[:2000], "payload": body.get("payload") or {}})
            return self._json(200, {"ok": True})
        if path == "/v1/approve":
            # Owner key ONLY. Entry tokens are deliberately rejected here.
            if not _eq(self.headers.get("X-Owner-Key", ""), OWNER_KEY):
                return self._json(401, {"error": "owner key required"})
            job = JOBS.get(str(body.get("job", "")))
            if not job or job["state"] != "awaiting_approval":
                return self._json(404, {"error": "no job awaiting approval"})
            job["state"] = "accepted"
            publish(job["id"], {"kind": "approval_grant", "text": "Owner approved."})
            threading.Thread(target=dispatch, args=(job,), daemon=True).start()
            return self._json(200, {"ok": True, "id": job["id"]})
        self._json(404, {"error": "not found"})

    def log_message(self, fmt, *args):  # no request-line logging: URLs/headers never printed
        pass


if __name__ == "__main__":
    print(f"HERM Bridge on :{PORT} | entry enabled: {[k for k, v in ENTRY.items() if v]} | owner key set: {bool(OWNER_KEY)}")
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
