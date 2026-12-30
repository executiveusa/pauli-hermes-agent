#!/usr/bin/env python3
"""Smoke test for herm_bridge.py. Uses throwaway test tokens, local port, no real services."""
import json, os, subprocess, sys, time, urllib.request, urllib.error, pathlib

HERE = pathlib.Path(__file__).resolve().parent
env = {"PATH":os.environ.get("PATH","/usr/bin:/bin"), "PYTHONDONTWRITEBYTECODE":"1", "HERM_BRIDGE_PORT":"8659", "HERM_TOKEN_INSTINCT":"t-inst", "HERM_TOKEN_DOTS":"t-dots",
       "HERM_OWNER_KEY":"owner-test", "HERM_FLEET_TOKEN":"fleet-test", "HERM_DISPATCH_ENABLED":"false"}
env["HERM_TARGET_STARNET"]="http://127.0.0.1:1"
env["HERM_TARGET_POSTIZ"]="http://127.0.0.1:1"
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
    s, _ = call("POST", "/v1/report", {"job": d["id"], "kind": "result", "text": "done"}, {"X-Fleet-Token": "fleet-test"}); check("fleet report cannot finalize unauthorized parked write -> 409", s == 409)
    check("social write waits for owner approval", d["state"] == "awaiting_approval")
    s, _ = call("GET", f"/v1/events?job={d['id']}", headers={"X-Entry-Token":"t-inst"})
    check("cross-door SSE denied", s == 404)
    s, _ = call("GET", "/v1/events?job=unknown", headers={"X-Entry-Token":"t-dots"})
    check("unknown SSE job denied", s == 404)
    s, d4 = call("POST", "/v1/intake", {"text":"rollback the site","lane":"ops"}, {"X-Entry-Token":"t-dots"})
    check("lane hint cannot downgrade rollback", s == 202 and d4["risk"] == "RED" and d4["state"] == "awaiting_approval")
    s, d5 = call("POST", "/v1/intake", {"text":"restart the service","lane":"ops"}, {"X-Entry-Token":"t-dots"})
    check("lane hint cannot downgrade restart", s == 202 and d5["risk"] == "RED")
    s, _ = call("GET", "/v1/map")
    check("anonymous map denied", s == 401)
    with urllib.request.urlopen(urllib.request.Request(B+"/v1/map",headers={"X-Entry-Token":"t-dots"}),timeout=5) as r:
        check("authenticated map readable",r.status == 200 and b"HERM SYSTEM MAP" in r.read())
    payload={"text":"research a synthetic topic","idempotency_key":"fixture-123"}
    s,p1=call("POST","/v1/intake",payload, {"X-Entry-Token":"t-dots"})
    s,p2=call("POST","/v1/intake",payload, {"X-Entry-Token":"t-dots"})
    check("same idempotency key returns same job",p1["id"]==p2["id"])
    payload["text"]="research another topic"
    s,_=call("POST","/v1/intake",payload,{"X-Entry-Token":"t-dots"})
    check("changed replay rejected",s==409)
    time.sleep(0.2)
    s,p3=call("GET",f"/v1/jobs/{p1['id']}",headers={"X-Entry-Token":"t-dots"})
    check("configured target parked when dispatch disabled",p3["state"]=="queued")
    s,p4=call("POST","/v1/intake", {"text":"research owner-test and t-inst"}, {"X-Entry-Token":"t-dots"})
    s,p5=call("GET",f"/v1/jobs/{p4['id']}",headers={"X-Entry-Token":"t-dots"})
    check("known tokens redacted in job reply","owner-test" not in str(p5) and "t-inst" not in str(p5))
    audit=(HERE/"herm_audit.jsonl").read_text()
    check("audit excludes raw task text and synthetic secrets","owner-test" not in audit and "t-inst" not in audit and "synthetic topic" not in audit)
finally:
    p.terminate()
    p.wait(timeout=5)
print("ALL PASS" if not fails else f"{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
