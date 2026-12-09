"""Offline MAXX task planner. No network, publishing, credentials or media writes."""
import argparse
import hashlib
import json
import re
import sys

ROLES = (
    ("extract", "riverside-flow", "Timecoded evidence ledger; label claims"),
    ("narrative", "riverside-flow", "Locked narrative spine and single CTA"),
    ("edit", "cinematic-master-editor", "Long edit and three captioned clips"),
    ("copy", "scroll-media-operator", "Article/newsletter and three social drafts"),
    ("review", "gauntlet-loop", "Independent review receipt; reject or request revision"),
    ("approval", "human", "Exact-artifact and destination approval; no publishing"),
    ("followup", "black-swan-skills", "Optional relationship follow-up draft; no send"),
)
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}")

def require(condition, message):
    if not condition:
        raise ValueError(message)

def identifier(value):
    return isinstance(value, str) and ID.fullmatch(value) is not None

def plan(data):
    require(isinstance(data, dict), "intake must be an object")
    allowed = {"tenant_id", "recording_id", "transcript_version", "consent_receipt_id",
               "rights_confirmed", "participants_consented", "processing_authorized",
               "sensitive_material", "source_provider", "segments", "cta",
               "budget_cents", "estimated_cost_cents"}
    require(set(data) == allowed, "intake fields must match the documented schema")
    for key in ("tenant_id", "recording_id", "transcript_version", "consent_receipt_id"):
        require(identifier(data[key]), "invalid identifier: " + key)
    for key in ("rights_confirmed", "participants_consented", "processing_authorized"):
        require(data[key] is True, "authorization missing: " + key)
    require(data["sensitive_material"] is False, "sensitive or unknown material is blocked")
    require(data["source_provider"] in ("riverside", "manual"), "unsupported source")
    require(data["cta"] in ("business_inquiry", "speaking_inquiry", "newsletter_signup"),
            "CTA must be non-clinical and approved separately")
    cap, estimate = data["budget_cents"], data["estimated_cost_cents"]
    require(type(cap) is int and type(estimate) is int and 0 <= estimate <= cap <= 25000,
            "cost estimate exceeds authorized sprint ceiling or is invalid")
    segments = data["segments"]
    require(isinstance(segments, list) and 0 < len(segments) <= 10000,
            "timecoded source segments required")
    previous = -1
    for segment in segments:
        require(isinstance(segment, dict) and set(segment) == {"start_ms", "end_ms"},
                "segments must contain timecodes only; keep transcript private")
        start, end = segment["start_ms"], segment["end_ms"]
        require(type(start) is int and type(end) is int and 0 <= start < end and start >= previous,
                "invalid or unordered source timecodes")
        previous = end
    digest = hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    tasks = []
    for stage, role, output in ROLES:
        tasks.append({"task_id": digest + ":" + stage, "stage": stage, "role": role,
                      "depends_on": [tasks[-1]["task_id"]] if tasks else [],
                      "tenant_id": data["tenant_id"], "status": "pending",
                      "output": output, "source_recording_id": data["recording_id"],
                      "transcript_version": data["transcript_version"],
                      "consent_receipt_id": data["consent_receipt_id"]})
    return {"schema_version": 1, "plan_id": digest, "tenant_id": data["tenant_id"],
            "source_provider": data["source_provider"], "source_segments": segments,
            "cta": data["cta"], "budget_cents": cap, "estimated_cost_cents": estimate,
            "status": "planned_only", "publish_authorized": False,
            "send_authorized": False, "spend_authorized": False, "tasks": tasks}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("intake", help="Private JSON intake file")
    args = parser.parse_args()
    try:
        with open(args.intake, encoding="utf-8") as handle:
            result = plan(json.load(handle))
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, TypeError):
        print("MAXX intake rejected; check schema, consent, source and budget.", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
