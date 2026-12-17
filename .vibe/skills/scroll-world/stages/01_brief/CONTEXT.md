# 01_brief - the brief, the journey and the route

One job: turn the owner's intent into a written brief with a feeling curve and one peak, and pick the route.

Paths and the verdict format: `skills/scroll-world/_shared/runs.md`.

## Inputs

- Working (inside a W5 run): `{run}/01_grill/brief.md` and `{run}/04_wireframe/contract.md`; reuse every answer they hold
- Working (alone): the owner's request, and any photos, footage, product shots or brand kit they already have
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/UPSTREAM-SKILL.md` (sections "Step 0: The brief and creative authority" and "Step 1: The brief, journey first" only)
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/feel.md`
- Reference (every run): `skills/scroll-world/_shared/routes.md`
- Reference (every run): `skills/scroll-world/vendor/scroll-craft/references/approved-collection.md` (section "1. Establish the actual brand before art direction" only)

Do NOT load: the Gemini notes, the engines, the vendored scripts, Scroll World's pipeline. Nothing is generated in this stage.

## Process

1. Ask only what the inputs do not already answer, in one pass: ScrollCraft's eight topics, then what the site is, what the visitor must believe by the end, and the one action. Ask the subject openly, never as a made-up menu.
2. Question 7 decides the route: "one unbroken world, distinct scenes, or distinct scenes with one flight at the peak?" Offer Layers, World and Hybrid plainly, with routes.md's one-line cost of each. Write the route and the owner's words for it.
3. Write the journey (four to seven beats), the feeling curve (one line per beat: the emotion, then what on screen causes it), the peak as the sentence a visitor would tell a friend, and "It's the site where ___".
4. Research the real brand before any art direction (approved-collection.md section 1): what it sells, to whom, where, and in what words; mark each fact as checked or assumed.
5. List every asset the owner already has, with its rights noted. Real assets come before generated ones.
6. If the owner delegated creative direction in words, write the brief yourself, mark it `Self-authored under explicit creative delegation`, and quote the delegation.
7. Run the preflight in `_shared/runs.md` and record anything missing in `owned-assets.md`.

## Outputs

- `BRIEF.md` (answers in the owner's words, journey, feeling curve, peak, tell-someone sentence) -> `{scroll}/01_brief/`
- `route.md` (Layers, World or Hybrid, with the owner's words) -> `{scroll}/01_brief/`
- `owned-assets.md` (what exists, where, and who holds the rights) -> `{scroll}/01_brief/`

## Check

The owner reads `BRIEF.md` and `route.md` and says yes, or the brief records their explicit delegation. Write `{scroll}/01_brief/check.md` with `pass` and their words, or `fail: <what they changed>`.
