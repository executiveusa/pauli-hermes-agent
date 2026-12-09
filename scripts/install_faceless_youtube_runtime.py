#!/usr/bin/env python3
"""Idempotently register faceless channel and Where's Pauli revenue cron jobs in Hermes."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from cron.jobs import create_job, list_jobs


JOB_NAME = "faceless-youtube-channel-os"
PAULI_JOB_NAME = "wheres-pauli-revenue-ops"

PROMPT = """Run one autonomous heartbeat of the faceless-youtube-channel-operator.
Read its ICM operating contract, authority policy, channel-os state machine, and current benchmark evidence first.
Continue the highest-priority non-blocked stage for the active channel. Research, package, script, QA, production preparation, derivatives, measurement, and learning may proceed automatically within configured budgets. Reuse existing verified artifacts and idempotency receipts instead of regenerating expensive work.
Do NOT publish, schedule a public upload, spend outside a preapproved budget, change account settings, or bypass login/MFA/CAPTCHA. If one of those gates is reached, write a compact owner approval receipt and stop at that gate. If there is no active approved channel thesis yet, perform evidence-backed discovery/validation and stop at the initial thesis approval gate.
Use the executable runtime under tools/faceless_youtube_runtime for state/receipts and provider doctor checks. Sollo is an execution provider, never the strategy authority. End with DECISION, WORKFLOW STATE, CHANGES, PROOF, COST, BLOCKER, NEXT."""

PAULI_PROMPT = """Run one autonomous heartbeat of the Where's Pauli faceless revenue mission.
Load skills/workflows/faceless-youtube-channel-operator/missions/wheres-pauli-revenue-ops.md first, then load the /wheres-pauli workflow and current source-of-truth files from executiveusa/wherespauli and executiveusa/YAPPYVERSE-FACTORY.
Advance exactly one highest-value non-blocked task across the three active workstreams: Digital Mascot revenue, Yappyverse shared commerce platform, or Pauli Eldorado Evidence Puzzle experiment.
Do real work: inspect current repo/evidence state, research when needed, create or improve a durable artifact/branch/PR/receipt, and independently QA the result. Reuse existing canon and approved assets.
Do NOT publish publicly, send outreach, spend money, place Printify sample orders, send Printify orders to production, change payout/account settings, make charitable-sales claims, alter domains, or weaken Pauli's reveal rules without explicit owner approval.
Do not create generic filler content or random merch. Every short/product must map to approved Pauli story authority and a measurable commercial or impact hypothesis.
If blocked only by an approval/paid/legal/public action, write one compact owner approval receipt and stop. End with DECISION, WORKSTREAM, CHANGE, PROOF, COST, COMMERCIAL IMPACT, IMPACT VALUE, RISK, BLOCKER, NEXT."""


def ensure_job(*, name: str, prompt: str, schedule: str, repo: Path) -> dict:
    existing = [job for job in list_jobs() if job.get("name") == name]
    if existing:
        return {"status": "exists", "job": existing[0]}
    job = create_job(
        prompt=prompt,
        schedule=schedule,
        name=name,
        deliver="local",
        skills=["faceless-youtube-channel-operator"],
        workdir=str(repo),
    )
    return {"status": "created", "job": job}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=str(Path.cwd()), help="Absolute Hermes checkout path on the server")
    parser.add_argument("--schedule", default="0 */6 * * *", help="Generic faceless channel OS cron")
    parser.add_argument("--pauli-schedule", default="15 */8 * * *", help="Where's Pauli revenue ops cron")
    args = parser.parse_args()

    repo = Path(args.repo).expanduser().resolve()
    if not repo.is_dir():
        raise SystemExit(f"repo does not exist: {repo}")

    result = {
        "faceless_youtube": ensure_job(
            name=JOB_NAME,
            prompt=PROMPT,
            schedule=args.schedule,
            repo=repo,
        ),
        "wheres_pauli_revenue_ops": ensure_job(
            name=PAULI_JOB_NAME,
            prompt=PAULI_PROMPT,
            schedule=args.pauli_schedule,
            repo=repo,
        ),
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
