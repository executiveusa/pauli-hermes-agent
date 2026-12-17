# vox-explainer recipe — provenance and cost note

Adopted Dec 10, 2026 on Bambu's order ("Add that to the video skills in vibe engineering")
after the Nick Automates short https://youtube.com/shorts/McsGk1o6Rlo
("Make VOX Style Animations With Claude AI Using This Free Skill").

- Source: https://github.com/CK42BB/vox-explainer-skill (MIT license, LICENSE file included).
- Nick Automates' own Vox skill is NOT publicly available (his public repo
  nickautomations/skills does not contain it); this is the best licensed equivalent of the
  same pipeline: topic -> script -> voiceover -> keyframes -> animation -> music -> ffmpeg assembly.
- Nick's version pairs the skill with Higgsfield (hosted, paid credits) for the cut-out images.
  This version rides the Atlas Cloud API (Seedream / Gemini Omni Flash / xAI TTS / MiniMax),
  about $3-8 per 60-second film. Running this recipe spends money: get Bambu's word first.
  Adding it here cost $0.
- Fit in this studio: the studio covers local finishing (ffmpeg, subs, -16 LUFS mastering).
  This recipe adds the hosted one-prompt explainer lane. Local alternative for keyframes:
  generate stills with the studio's own tools, animate via scripts/gpu-i2v-bridge.py.
- Rejected lookalikes from screening: Anil-matcha/vox-ai-motion-graphics-generator and
  EricTechPro/vox (no license). OpenMontage remains excluded (AGPL-3.0).
