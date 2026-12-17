#!/usr/bin/env python3
"""Study one public website with Craft Anything's inspection tools over MCP and write a capture folder.

Usage: study_site.py <craft-anything-cli path> <url> <new output folder> [width ...]
Needs: a Craft Anything CLI release (see ../PROVENANCE.md), Chromium or Chrome on the machine.
No AI backend is needed. Run it in a disposable sandbox: it launches a private browser that runs the page's scripts,
so it passes --allow-run (the CLI otherwise refuses to open a page without a person's consent).
Prints one line per tool call and exits non-zero when a step fails.
"""
import json
import os
import subprocess
import sys
import tempfile


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    cli, url, out = sys.argv[1:4]
    widths = [int(w) for w in sys.argv[4:]] or [1440, 390]
    if os.path.exists(out):
        sys.exit("output folder must not exist yet: " + out)
    home = tempfile.mkdtemp(prefix="craft-home-")
    proj = os.path.join(home, "study.cany")
    p = subprocess.Popen([cli, "mcp", "--allow-run", "--project", proj], stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                         env=dict(os.environ, HOME=home))
    n = 0

    def rpc(method, params=None, notify=False):
        nonlocal n
        msg = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        if not notify:
            n += 1
            msg["id"] = n
        p.stdin.write(json.dumps(msg) + "\n")
        p.stdin.flush()
        while not notify:
            line = p.stdout.readline()
            if not line:
                sys.exit("MCP server closed")
            d = json.loads(line)
            if d.get("id") == n:
                return d

    def call(name, args):
        r = rpc("tools/call", {"name": name, "arguments": args})
        text = (r.get("result", {}).get("content") or [{}])[0].get("text", "")
        data = json.loads(text) if text.startswith("{") else {}
        ok = "error" not in data and "error" not in r
        print(("ok   " if ok else "FAIL ") + name, (data.get("error", {}) or {}).get("code", ""))
        if not ok:
            p.terminate()
            sys.exit(1)
        return data

    rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                       "clientInfo": {"name": "vibe-engineering", "version": "1"}})
    rpc("notifications/initialized", notify=True)
    call("web_site_open", {"url": url, "width": max(widths)})
    call("web_site_capture", {"output_directory": out, "widths": widths})
    call("web_site_close", {})
    p.terminate()
    print("capture folder:", out)


if __name__ == "__main__":
    main()
