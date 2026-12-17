# 07_verify - verify it by scrolling

One job: prove the page holds at every scroll position, on desktop, phone and with motion reduced, and that it feels the way the brief said. The builder does not judge their own page.

Paths and the verdict format: `skills/scroll-world/_shared/runs.md`.

## Inputs

- Working (this run): `{scroll}/06_build/pages.md` and the page it names, at the commit it records
- Working (this run): `{scroll}/01_brief/BRIEF.md` (the feeling curve and peak) and `{scroll}/02_score/score.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/verify.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/feel.md` (section 6, the feel check)
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/hero-depth.md` (section "Acceptance")
- Reference (every run): `skills/scroll-world/_shared/truth.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/approved-collection.md` (section "7. Require visual and functional evidence before delivery")
- Reference (phone defects only): `skills/scroll-world/vendor/scroll-craft/references/device-diag.html`
- Reference (World only): `skills/scroll-world/vendor/scroll-world/UPSTREAM-SKILL.md` (section "Step 8 — QA the seams")

Do NOT load: the generator scripts, the Gemini notes, the builder's notes beyond `pages.md`.

## Process

1. A reviewer who is not the builder named in `pages.md` does this stage: another person, or another agent session, of a different model family where one is available. Record the reviewer's model and session or run id.
2. Serve and shoot with `vendor/scroll-craft/scripts/serve.mjs` and `shoot.mjs`: desktop, phone at 390x844, and `--reduced-motion`. Read the contact sheets; the harness proves motion, not quality. On World, the harness cannot see Scroll World's engine settle, so also run that engine's seam QA (Step 8) at every joint.
3. Check hero-depth.md's acceptance list: planes visibly move at different rates, no duplicate subject, hole, halo or floating contact, the headline readable at the start, a clean hand-off to the next section, phone and reduced motion complete.
4. Scroll cold and write one word per act for what you felt, then compare it with the brief's curve. Where they disagree, the page is wrong.
5. Check truth.md against what is on screen.
6. Check approved-collection.md section 7's evidence on the final package: controls, downloads and form outcomes work, not only the pictures.
7. Say plainly what was not checked. Headless Chrome is not a phone: name whether the page was opened on a real device, and if not, that it still needs to be. To open it on a phone over Wi-Fi, `serve.mjs --lan` exposes everything under `--root` to that network, so stop it right after. When a phone shows a defect, put `device-diag.html` beside the page on the first round and let the phone report.
8. On a pass, append the build's row to the fingerprint registry.

## Outputs

- contact sheets for desktop, phone and reduced motion -> `{scroll}/07_verify/shots/`
- `verify.md` (what was checked and how, the feel-check diff, defects found, what was not verified) -> `{scroll}/07_verify/`

## Check

Write `{scroll}/07_verify/check.md`: `pass` with the reviewer and model when every acceptance item holds and the felt curve matches the brief, or `fail: <item>`. A `by:` line naming the builder voids the pass. Inside a W5 run, the page then goes on to W5 stage 07, the gauntlet; alone, launch still needs the owner's yes in `{scroll}/launch.md`.
