# Skills index (load this first, nothing else yet)

Machine-readable routing and source provenance: [registry.json](registry.json). The canonical House Skill and current ICM stage take precedence. Agents should select **one** workflow, open its WORKFLOW.md, and read only the current step's skill source. The public website and `/api/v1/workflow-router` consume this same registry; they cannot execute review or approve a release.

Pick one row by its trigger, open that WORKFLOW.md, follow it. Do not load other workflows or any step source ahead of need.

| Workflow                                                              | Load when                                                                                         |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| [Intake to spec](w1-intake-to-spec/WORKFLOW.md)                       | a request is fuzzy, new, or big; before any build                                                 |
| [Build](w2-build/WORKFLOW.md)                                         | a spec exists and work should start                                                               |
| [Proof and review](w3-proof-and-review/WORKFLOW.md)                   | anything is about to be called done, merged, or shipped                                           |
| [Ship and operate](w4-ship-and-operate/WORKFLOW.md)                   | proof passed and a release is wanted                                                              |
| [Vibe design](w5-web-design/WORKFLOW.md)                              | any website, app, or brand is designed, built or launched (its stage 01 does the intake; skip W1) |
| [Copy and voice](w6-copy-and-voice/WORKFLOW.md)                       | text will be read by people                                                                       |
| [Research and skill making](w7-research-and-skill-making/WORKFLOW.md) | facts are needed, or a new skill should be made                                                   |
| [Media generation](w8-media-gen/WORKFLOW.md)                          | images, video, or audio must be produced                                                          |
| [Decks and docs](w9-decks-docs/WORKFLOW.md)                           | slides, PDFs, documents, or diagrams are needed                                                   |

Also: [AGENTS.md](AGENTS.md) (how to load), [CONSUMERS.md](CONSUMERS.md) (how to mount), [sources/SOURCES.md](sources/SOURCES.md) (pins).

Video skills live together in one area: [skills/video](../video/) (owner order, Dec 10, 2026).

HumanLayer agent-loop skills (MIT, adopted Dec 10, 2026) live in [humanlayer/](humanlayer/) - standalone, not part of the w-router; read its PROVENANCE.md first.
