#!/usr/bin/env python3
"""Smoke test for herm_bridge.py. Uses throwaway test tokens, local port, no real services."""
import json, os, subprocess, sys, time, urllib.request, urllib.error, pathlib

HERE = pathlib.Path(__file__).resolve().parent
env = {**os.environ, "HERM_BRIDGE_PORT": "8659", "HERM_TOKEN_INSTINCT": "t-inst", "HERM_TOKEN_DOTS": "t-dots",
       "HERM_OWNER_KEY": "owner-test", "HERM_FLEET_TOKEN": "fleet-test"}
for k in [k for k in env if k.startswith("HERM_TARGET_")]:
    del env[k]
p = subprocess.Popen([sys.executable, str(HERE / "herm_bridge.py")], env=env, stdout=subprocess.DEVNULL)
time.sleep(1.2)
B = "http://127.0.0.1:8659"
fails = []

def call(method, path, body=None, headers=None):
    req = urllib.request.Request(B + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json", **(headers or {})}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode() or "{}")

def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

try:
    s, d = call("GET", "/healthz"); check("healthz ok, dots+instinct enabled, duet disabled (fail closed)",
        s == 200 and d["entry_points_enabled"] == ["dots", "instinct"])
    s, _ = call("POST", "/v1/intake", {"text": "hi"}); check("intake without token -> 401", s == 401)
    s, d = call("POST", "/v1/intake", {"text": "make a 9:16 reel of the win"}, {"X-Entry-Token": "t-inst"})
    check("video intake -> 202 lane=video GREEN", s == 202 and d["lane"] == "video" and d["risk"] == "GREEN")
    time.sleep(0.4)
    s, d2 = call("GET", f"/v1/jobs/{d['id']}", headers={"X-Entry-Token": "t-inst"})
    check("unconfigured target parks job as 'queued' (not dropped)", s == 200 and d2["state"] == "queued")
    s, d = call("POST", "/v1/intake", {"text": "deploy the site to production"}, {"X-Entry-Token": "t-inst"})
    check("deploy -> RED awaiting_approval", d["risk"] == "RED" and d["state"] == "awaiting_approval")
    jid = d["id"]
    s, _ = call("POST", "/v1/approve", {"job": jid}, {"X-Entry-Token": "t-inst"}); check("entry token CANNOT approve RED -> 401", s == 401)
    s, _ = call("POST", "/v1/approve", {"job": jid}, {"X-Owner-Key": "owner-test"}); check("owner key approves RED -> 200", s == 200)
    s, d = call("POST", "/v1/intake", {"text": "schedule a post for friday"}, {"X-Entry-Token": "t-dots"})
    check("social write -> YELLOW", d["lane"] == "social" and d["risk"] == "YELLOW")
    s, d3 = call("GET", f"/v1/jobs/{d['id']}", headers={"X-Entry-Token": "t-inst"}); check("one entry point cannot read another's job", s == 404)
    s, _ = call("POST", "/v1/report", {"job": d["id"], "kind": "result", "text": "done"}, {"X-Fleet-Token": "wrong"}); check("bad fleet token -> 401", s == 401)
    s, _ = call("POST", "/v1/report", {"job": d["id"], "kind": "result", "text": "done"}, {"X-Fleet-Token": "fleet-test"}); check("fleet report -> 200", s == 200)
finally:
    p.terminate()
print("ALL PASS" if not fails else f"{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
