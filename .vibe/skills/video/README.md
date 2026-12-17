# Video skills — one area

Every video skill lives under `skills/video/`. Owner order, Dec 10, 2026: "make sure all video skills are together in one area of the skills list."

## In this area

| Path | What it is |
| --- | --- |
| `cinematic-video-studio/` | The studio: open-source film/animation/finishing suite (Blender, Manim, MLT, FFmpeg, -16 LUFS audio, bilingual subs, GPU i2v bridge). Install: `cinematic-video-studio/scripts/install-studio.sh`, prove: `scripts/walk-test.sh`. |
| `peakcut/` | Rapid-content cutter under the flywheel: long video (talk, podcast, stream, launch) into captioned 9:16 clips. Pointer note to the owner's private PeakCut instance (MIT upstream, see its PROVENANCE.md); nothing posts without his yes. |
| `cinematic-video-studio/recipes/vox-explainer/` | One-prompt Vox-style explainer pipeline (folded MIT upstream, see its PROVENANCE.md; running it spends hosted API credits — owner's word first). |

## Named external recipes (adopted Dec 9, screened live on GitHub)

| Recipe | Source | Status |
| --- | --- | --- |
| subtitles + dubbing | VideoLingo (Apache-2.0) | adopted |
| sound effects | earshot (MIT) | adopted |
| motion graphics in code | Remotion | adopted, flag: paid company license at scale |
| animation styles | lemo-opuscar | reference only (MIT code; CC BY-NC docs, adapt allowed; never republish docs) |
| OpenMontage | AGPL-3.0 | excluded (competing studio, would force this repo open) |

## Related, not in this area

- Workflow router: `skills/workflows/w8-media-gen/` (images, video, audio intake).
- NOMADIC vertical-shorts pipeline and locked style: `executiveusa/animo-bambu-caelo` under `video/nomadic/` (personal home repo).
- `skills/reanimate/` clones web animations from references; it is a site skill, not film production.

Rule: a new video skill goes here or it does not ship.
