# HERM SYSTEM MAP — Canonical, Locked (2026-12-17)

> **Rule for every agent:** If you need to understand this system, read THIS file in the HERM repo (`executiveusa/pauli-hermes-agent`, `docs/SYSTEM_MAP.md`). Do not guess topology. Do not invent routes.
> Status legend: **VERIFIED** = observed live this session. **DECLARED** = from owner's description or repo metadata, not yet probed. Mark anything you probe.

## 1. Chain of command

```mermaid
flowchart TB
  OWNER(["Bambu (owner) — voice or text"])

  subgraph TOP["TOP LAYER — 3 entry points (they talk, they never execute)"]
    DOTS["ChatGPT Dots<br/>(Architect)"]
    DUET["Duet (Claude)"]
    INST["Instinct<br/>(voice agent, LiveKit)"]
  end

  subgraph ROUTE["ROUTING LAYER"]
    BRIDGE["HERM Bridge<br/>POST /v1/intake  ·  GET /v1/events (SSE)"]
    TERA["TERABITHIA<br/>work router + 2-key RED gate"]
  end

  HERM{{"HERM (Hermes) — FIRST MATE<br/>pauli-hermes-agent<br/>owns the map, assigns every job"}}

  subgraph FLEET["FLEET HERM CAN COMMAND"]
    SRV["Servers<br/>.209 agy-agent · .212 agy-client"]
    MAUS["Open Maus Bots<br/>pauli-mausbot"]
    CDEN["CodeDen<br/>coding agents"]
    COOL["Coolify<br/>deploys"]
    VID["Video repos<br/>BARS Studio · montage-remastered · motionmaster<br/>YAPPYVERSE-FACTORY · trail-mixx · PeakCut"]
    STAR["StarNet<br/>crownandcorestarnet / pauli-starnet"]
  end

  HEIS["HEISENBERG<br/>(inside StarNet — does the assigned work)"]

  OWNER --> DOTS & DUET & INST
  DOTS & DUET & INST -->|"intake only"| BRIDGE
  BRIDGE --> HERM
  HERM <-->|"classify + risk-gate"| TERA
  HERM --> SRV & MAUS & CDEN & COOL & VID & STAR
  STAR --> HEIS
  HEIS -.->|"report"| HERM
  SRV & MAUS & CDEN & COOL & VID -.->|"report"| HERM
  HERM -.->|"result events"| BRIDGE
  BRIDGE -.->|"SSE push"| DOTS & DUET & INST
```

**The one rule:** entry points *hand off*, HERM *decides*, fleet *executes*, everything *reports back up through HERM*. No entry point calls a fleet member directly.

## 2. Message envelope (every hop uses this)

```json
{
  "id": "job_20261217_0001",
  "parent_id": null,
  "from": "instinct",
  "to": "herm",
  "kind": "intake | assign | progress | result | error | approval_request | approval_grant",
  "text": "make a 9:16 reel of the Seahawks win and queue it in Postiz",
  "lane": "video",
  "risk": "GREEN | YELLOW | RED",
  "needs_approval": false,
  "payload": {},
  "ts": "2026-12-17T20:30:00Z"
}
```

## 3. Lanes — how HERM routes (HERM decides; Terabithia classifies risk)

| Lane | Trigger words / intent | Target | Notes |
|---|---|---|---|
| `video` | reel, clip, edit, render, shorts, faceless | BARS Studio `:4730` tools → montage-remastered / motionmaster / PeakCut | BARS owns fal.ai, MAGI-2, LTX/Wan, ACE-Step, Nano Banana |
| `music` | play, playlist, song, soundtrack | Trail Mixx `:8080` (play) · BARS `/api/tools/music` (generate) | |
| `social` | post, schedule, drop, caption | Postiz on `.209:5000` (declared route) | Direct bridge dispatch is disabled; use the existing tenant-scoped approved publishing workflow. |
| `code` | fix, build, refactor, PR | CodeDen (Claude/Codex sessions) | PR only, never push main |
| `deploy` | deploy, ship, restart, rollback | Coolify | **RED — two-key** |
| `ops` | server, docker, disk, logs | `.209` / `.212` via Rainier `:8645` | read = GREEN; write = YELLOW |
| `work` | research, offers, funnels, brand, growth | StarNet → Heisenberg | HERM writes the task, Heisenberg does it |
| `bots` | maus, bot, telegram, discord | pauli-mausbot fleet | |
| `memory` | remember, what did we decide | HERM Awareness Bus (`graph.sqlite`) | |

## 4. Risk gate (Terabithia's job — the only part of Terabithia worth keeping)

- **GREEN** — read, draft, generate, list, plan. Bridge intake is queued by default; only a separately enrolled, authenticated, loopback work gateway may receive an explicitly enabled GREEN task with an idempotency key.
- **YELLOW** — publish, send, write to a server, open a PR. Requires the separate owner gate before any execution; direct bridge writes stay parked until their reviewed downstream authority contracts are wired.
- **RED** — deploy, delete, spend money, DM people, change auth, touch `pi :5433`. **Two keys:** an agent may *request* (`approval_request`); only the owner's separate key may *grant* (`approval_grant`). HERM never self-approves. No entry point can grant.

## 5. Inventory

### Entry points (top layer)
| Name | What it is | Repo / location | Status |
|---|---|---|---|
| ChatGPT Dots | Owner's Architect GPT | custom GPT + Action → HERM Bridge | DECLARED (bridge code in this handoff) |
| Duet | Claude entry point | Claude project/Desktop + MCP → HERM Bridge | DECLARED |
| Instinct | Voice agent (phone + PWA, JEV `use_computer`) | `executiveusa/instinct-voice-agent` (local clone exists) | VERIFIED repo; moved to Rainier `:8645` per earlier session |

### HERM + routing
| Name | Repo | Notes |
|---|---|---|
| HERM / Hermes | `executiveusa/pauli-hermes-agent` (pushed 2026-12-17) | First mate. Same authority as "Cosmos" in `SOUL.md`/`HEART.md`. Also `crown-core-hermes`, `hermes-usb-portable` exist — treat as satellites, not the brain. |
| Rainier Gateway | on `.209:8645` | Front door that replaced Terabithia v1 in practice |
| Awareness Bus | `graph.sqlite` on `.209` | shared memory |
| Terabithia | `executiveusa/terabithia` (also `schoolofterabithia`, `terabithiaweb3`) | Router + RED gate. Keep as the classifier module inside HERM's path, don't run a second gateway. |

### Fleet
| Name | Repo | Where | Status |
|---|---|---|---|
| Server `.209` agy-agent | — | hermes-api, rainier, salish, crownandcore-starnet, postiz, peakcut, pi (air-gapped) | VERIFIED earlier |
| Server `.212` agy-client | — | bars-hermes `:8642`, genfeed `:3030`, infisical `:8088`, codeden | VERIFIED earlier |
| Maus bots | `pauli-mausbot` | servers | DECLARED |
| CodeDen | `executiveusa/codeden` (+ `codeden-sandbox`) | `.212` | VERIFIED |
| Coolify | — | server | DECLARED — HERM must probe |
| BARS Studio | `pauli-tars-demo-` | Surface `:4730` | VERIFIED |
| Trail Mixx | `trail-mixx-source-code` | Surface `:8080` | VERIFIED |
| Video repos | `montage-remastered`, `motionmaster`, `YAPPYVERSE-FACTORY`, `VisionClaw` | Surface scratch | VERIFIED present |
| StarNet | `crownandcorestarnet`, `pauli-starnet` (+ tenant variants: macs-starnet-, thp-agent-starnet, afromation-starnet, sweet-psilocybe-starnet, starnet-plugins) | `.209` | VERIFIED |
| Heisenberg | inside StarNet | `.209` | VERIFIED in repo: `starnet_gateway.py`, intake `POST /v1/heisenberg/tasks` |

## 6. Hard guardrails (all agents)
1. Never print/commit secrets. Keys live in Infisical (`.212:8088`) or Windows User env / `.env` (gitignored).
2. `pi :5433` is air-gapped. Nobody touches it without owner approval.
3. Cascadia (`cascadia-seattle-landing`) stays separate from BARS.
4. Entry points never execute. HERM never self-approves RED.
5. Every job gets an `id`, every hop gets logged to the Awareness Bus, every job ends in a `result` or `error` event back to the originating entry point.
6. If this map and reality disagree, reality wins — HERM updates this file in the same PR.

## 7. Open items HERM must resolve first

- **Bridge rollout boundary:** bind loopback only; authenticate map, intake, job and SSE reads; never persist raw task/report content. Keep dispatch disabled by default, with no external gateway route until independently reviewed. In-memory job/idempotency state is not durable across restart. Direct Postiz/ops/other write adapters remain HOLD; actual work gateway address, authenticated authority, asynchronous terminal receipt, and durable replay handling must be validated before enabling dispatch.
- ~~Where Heisenberg is defined / how StarNet accepts tasks.~~ **RESOLVED (verified in this repo):** `starnet_gateway.py` exposes `POST /v1/heisenberg/tasks` `{task, context}` (bearer), `GET /v1/heisenberg/tasks/{id}`, `POST /v1/approvals/{id}/decision`, `GET /v1/city/status`. It talks to the StarNet sidecar on `127.0.0.1:8787`. Deployed by `.github/workflows/deploy-starnet-heisenberg-vps.yml`.
- **Role conflict to settle with the owner:** Heisenberg's own system prompt in `starnet_gateway.py` (~L223) calls itself "the owner-facing First Mate and city manager." The owner's design says **HERM is the first mate** and Heisenberg is the StarNet worker HERM assigns to. Decide which wording is canonical and change the other.
- **Existing surfaces:** this repo's `SOUL.md`/`HEART.md` already name Command Center PWA, Telegram and BERD as owner surfaces, and Terabithia as the policy/router boundary. Dots, Duet and Instinct are **added** surfaces, not replacements. Same rule applies: surfaces are not authorities.
- Whether Coolify is reachable and which token HERM should use. (still unverified)
- HERM's existing HTTP API surface beyond `starnet_gateway.py`. The Bridge in `integrations/entry_bridge/` is a separate small service; reconcile it with the Hermes API/gateway before running both.
- Duet's exact connection method (MCP vs. project instructions). (still unverified)
