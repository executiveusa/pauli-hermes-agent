# MAXX Authority Sprint — landing and pilot release contract

## Design context (proposed, owner review pending)
Audience: founders, speakers and independent experts who have expertise but limited editing time. Job: understand the package, scope, ownership and price, then request a discovery conversation. Tone: editorial production studio, calm, direct, credible, not an AI SaaS dashboard. Direction: warm paper, forest ink, rust accent; large editorial serif, asymmetric layout, meaningful production timeline illustration. No fake portfolio, fabricated proof, decorative gradients, card grids, or urgency.

Source: executiveusa/pauli-impeccable-design- / source/skills/frontend-design/SKILL.md and typography, spatial, color, responsive, interaction, UX-writing references. Applied guidance directly; commands not executed in a design harness. Owner has requested no AI slop; palette, typography and headline are proposed decisions.

## Preview
Open landing/index.html directly or serve the directory with python -m http.server 8080 from landing. Use ?variant=b for the alternative headline; A is default. The page is dependency-free, no external assets, no tracking, no storage, no network form. The brief download is local, not a lead or booking. Noindex is not access control. No public deployment is authorized by this file. Do not use real client information in preview.

Production gate: confirm the canonical marketing site and existing approved booking/inquiry destination; replace the preview brief flow with that verified destination, retain explicit scope and privacy notice, remove preview labels and noindex only after owner approval. Verify receipt and attribution with a synthetic inquiry, remove synthetic data from CRM, and confirm production URL, mobile and keyboard flow. Do not add a competing site, CRM, checkout or new paid provider. No fake success states. Do not count downloads as qualified inquiries.

## Two-guest recording checklist
- Confirm host and both guests, written recording/processing and intended use permission, distribution rights, identity and role spelling, single audience and CTA. No patient/session material, minors or sensitive private information in this commercial pilot.
- Riverside manual-first: confirm account plan and guest links; run mic/camera/headphones and connection checks; separate tracks, backup and timecoded transcript where available. Record a verbal consent reminder, slate names and roles, and note any off-record requests. Do not claim provider settings until checked.
- Interview: opening context, actual story, concrete evidence, counterpoint, actionable takeaway, single CTA. Avoid leading claims and invented credentials. Ask each guest for corrections and boundaries. Stop if consent is withdrawn.
- Wait for uploads to finish; export authorized masters and transcript into tenant-private storage. Verify duration, track count, audio sync and timecode correspondence. Do not commit real recordings or personal data.
- Run maxx_plan.py; execute its packets manually through existing Hermes skills. For each output retain source timecodes, file hash, rights receipt, reviewer identity and decision. Use the existing cinematic editor and Scroll Media workflow, not a new video service.
- Review independently for context, factual claims, audio, framing, captions, accessibility and rights. Require exact asset/version/destination approval before publishing. Keep masters, deliverables and review receipts private until authorized.

## A/B and cron
Only one variable: headline A vs B; all other copy and scope fixed. Explicit preview URL assignment is not randomized production traffic. Before activation, use the existing analytics provider with consent and a stable assignment, deduplicated unique exposure and event counts, matching audience and window. Primary metric qualified inquiries per eligible unique exposure; secondary metrics are booking requests and completed views. Brief downloads are diagnostic only. No tracking of private content or patient information.

Use scripts/maxx_ab.py with a private JSON record containing experiment_id, metric, window_hours (24, 72, 168), same_audience, same_window, one_variable, a and b objects with integer exposures and events. Events must count unique exposed people, not raw repeated clicks. It emits INCONCLUSIVE, RETEST, KEEP_A or KEEP_B, never publish authority. At 7 days require at least 100 exposures and five events per arm, at least two percentage points and 20% relative lift; these are proposed pilot thresholds, not a significance test. Keep decisions directional; repeat with a preregistered sample-size/statistical plan before making causal claims.

Reuse ICM/AB-TESTING-AND-CRON.md jobs: 24h pulse, 72h evaluation, 7d learning, follow-up draft, weekly Black Swan. Pass only verified aggregated metrics to the evaluator. Cron stays disabled until analytics source, timezone, operator, tenant isolation, cost cap and delivery destination are verified. No automatic winner rollout or outreach.

## Black Swan experiment
Hypothesis: consented guest conversations yield more qualified commercial introductions than content alone. For four authorized conversations, record explicit guest-stated opportunities, source timestamps, permission to follow up, owner, next action and outcome. No inferred sensitive traits. Compare qualified introductions and paid inquiries against direct outreach using the same definition; small samples are directional. Stop if no permission or no actionable signal. A gifted pilot is not willingness-to-pay proof.

## Release and rollback
CI static tests are not browser proof. Review 320, 390, 768, 1440 px; keyboard focus, labels, contrast, FAQ, reduced motion, brief download and variant parity. Test the real CTA separately after wiring. Obtain independent review and complete one authorized recording before claiming the engine operational. Close draft PR or revert isolated commits; disable cron and unpublish affected assets if released. Do not change production DNS, spend, or deploy provider credentials. Owner approvals: price, brand direction, canonical site/CTA, pilot consent and release.
