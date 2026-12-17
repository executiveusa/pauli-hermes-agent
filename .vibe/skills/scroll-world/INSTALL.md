# Install for any agent

The skill is a folder with a `SKILL.md` (name and description in YAML front matter, then Markdown), which is the open Agent Skills format. Every agent below reads the same folder. Link it rather than copy it, so a `git pull` of this repository updates every agent at once.

In the commands, `VIBE` is your checkout of executiveusa/vibe-engineering.

## Claude Code

- Working inside this repository: nothing to install; open `skills/scroll-world/SKILL.md`.
- In another project: `mkdir -p .claude/skills && ln -s "$VIBE/skills/scroll-world" .claude/skills/scroll-world`
- For every project on this machine: `ln -s "$VIBE/skills/scroll-world" ~/.claude/skills/scroll-world`

## Google Antigravity and Gemini CLI

Both read the open Agent Skills format, and both read a project's `.agents/skills/` folder, so one link serves both.

Gemini CLI (per its skills docs, https://geminicli.com/docs/cli/skills/, as returned by a search on 2026-12-09): workspace skills in `.gemini/skills/` or `.agents/skills/`; user skills in `~/.gemini/skills/` or `~/.agents/skills/`. Check with `gemini skills list`. If a linked folder is not listed, copy it instead and update the copy by re-copying.

Antigravity: these paths come from Mete Atamel's tests of each Antigravity flavour, which quote Antigravity's own docs (https://atamel.dev/posts/2026/07-01_where_agy_agent_skills/, read 2026-12-09). Antigravity's docs were not opened directly; if a path stops working, check https://antigravity.google/docs/skills.

- One project (Antigravity, Antigravity IDE and Antigravity CLI all read it): `mkdir -p .agents/skills && ln -s "$VIBE/skills/scroll-world" .agents/skills/scroll-world`
- Every project: `mkdir -p ~/.gemini/config/skills && ln -s "$VIBE/skills/scroll-world" ~/.gemini/config/skills/scroll-world` (the one global folder all three Antigravity flavours read in that test).

Ask the agent "which skills are installed?" (or run `/skills` in the Antigravity CLI) to confirm it sees `scroll-world`.

Antigravity and Gemini CLI already talk to Gemini, but the layer stage still calls the Gemini API through `scripts/nano-banana.mjs`, so they need the same API key as any other agent.

## Codex and other agents

Add one line to the project's agent instructions: "For scroll-led or layered websites, read skills/scroll-world/SKILL.md (or the linked copy) and follow its stages."

## The Gemini API key

1. Create a key in Google AI Studio (https://aistudio.google.com/api-keys). Paid image output needs billing on the key's project.
2. Make it available as `GEMINI_API_KEY`, one of:
   - injected by your secrets vault at run time (for example `infisical run -- node skills/scroll-world/scripts/nano-banana.mjs ...`), or
   - a line `GEMINI_API_KEY=...` in the target project's `.env`, which must be listed in `.gitignore`.
3. Never write the key into this skill, a prompt, a brief, a run file or a commit. The script reads it and never prints it.

Optional: `NANO_BANANA_MODEL` overrides the model id (see `_shared/gemini.md`). `KIE_AI_API_KEY` is needed only for ScrollCraft's own clip generator in stage 05.

## Camera clips (World and Hybrid routes only)

Stage 05 makes clips with the Higgsfield CLI, as `vendor/scroll-world/UPSTREAM-SKILL.md` Step 0 describes: install the `higgsfield` CLI, then the owner signs in with `higgsfield auth login` (an interactive sign-in only they can do) and picks a workspace with credits. ScrollCraft's `kie.mjs` with `KIE_AI_API_KEY` is the other option. The Layers route needs neither.

## A symlink caveat

ScrollCraft 0.3.1's `workspace.mjs` prints nothing when run through a symlinked path. Run it through the real path: `node "$(realpath .agents/skills/scroll-world)/vendor/scroll-craft/scripts/workspace.mjs" --ensure`. The other scripts work through the link.

## Preflight

```bash
node skills/scroll-world/scripts/nano-banana.mjs generate "test" --dry-run   # request shape, no key, no spend
node skills/scroll-world/vendor/scroll-craft/scripts/doctor.mjs              # node, ffmpeg, playwright, Chrome
python3 -c "import PIL"                                                      # check_layers.py needs Pillow
```
