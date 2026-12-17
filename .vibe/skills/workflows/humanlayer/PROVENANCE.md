# PROVENANCE — skills/workflows/humanlayer

Adopted 2026-12-10 on the owner's word (WhatsApp 3:23 AM CST: "add that to vibe enginerring and merge it as part of our skill set", with link, relayed by Main).

- Upstream: https://github.com/humanlayer/skills (HumanLayer), MIT License, upstream commit 4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329 (main, 2026-11-01).
- What was taken: all 7 plugin skills (rpi with its agents/, show-me, visual-pr, design-control-loop, build-iterated-agentic-loop, improve-claude-md, narrow-react-prop-types) plus the upstream LICENSE (kept verbatim, required by MIT).
- What was not taken: .claude-plugin marketplace metadata and scripts/ (sync/test harness for the upstream marketplace); not needed for house use.
- Placement: grouped here under skills/workflows/humanlayer/ so the w1-w9 workflow router (INDEX.md, registry.json) stays clean. These are NOT wired into registry.json stages; they are standalone skills an agent loads directly when their trigger matches.
- Known overlaps with house skills (kept, not merged; owner decides any collapse): build-iterated-agentic-loop overlaps skills/loop-engineering; rpi overlaps w1/w2 stages and skills/deep-work; visual-pr overlaps skills/multiverse-proof/public-proof; design-control-loop overlaps w3-proof-and-review.
- House guardrails (override anything upstream where they conflict): publish gate stands (nothing publishes without the owner's word); upstream files are immutable reference — house edits go in this file or a local OVERRIDE.md, never silently into the upstream files.
