# ai-06 — Can AI hear an ileus? Bowel-sound pilot

**Status: signal-level pilot complete on the public corpus; multimodal-LLM audio classification arm coded next (needs API access for audio-capable models).**

## Draft abstract (DDW)

**Title:** Before asking whether AI can hear an ileus: a signal-level census of 2,908 annotated bowel-sound events shows clean acoustic class structure

**Background:** Auscultation is medicine's oldest abdominal test and gastroenterology's most ignored modality in AI research. Whether general-purpose multimodal AI can classify bowel sounds (normal, hyperactive, absent) is untested. Before benchmarking AI, we characterized the public training corpus itself.

**Methods:** We analyzed the public figshare bowel-sound dataset (4 subjects, WAV recordings with Audacity event annotations; Mansour 2025, figshare 28595741) plus two peristalsis clips. Events carry expert labels: SB (single burst/solitary clicks), MB (multiple bursts), CRS (continuous random sound), HS (harmonic sound). We computed event censuses, per-recording SB+MB event rates (a motility proxy), and spectral features per event (duration, RMS, spectral centroid, peak frequency) at 16 kHz.

**Results:** 2,908 annotated events across 7 recordings: 2,157 SB, 379 MB, 311 CRS, 61 HS. Event rates varied 5-fold across recordings (11.0-58.2 SB+MB events/min), consistent with real inter-subject motility variation. Classes separate cleanly on simple features: SB are brief clicks (median 44 ms, IQR 37-58), MB longer bursts (1.17 s), CRS crepitating sweeps (0.64 s, RMS 3x SB), HS whistling sweeps (0.24 s, RMS 6.5x SB). Spectral centroids cluster near 270 Hz with peaks at 190-250 Hz.

**Conclusions:** The public corpus has the structure needed to benchmark audio-capable AI: thousands of expert-labeled events with cleanly separable acoustic classes and realistic rate variation. The companion ML benchmark (arXiv:2502.15607) shows trained classifiers work on these features; the open question for DDW is whether a general-purpose multimodal LLM, given raw audio and no training, approaches that performance - our classification arm runs that test next. Limitations: 4 subjects, no ileus/pathology labels; pathology-grade claims need a clinical corpus.

## Reproduce

Download the MP3s/annotations (Drive folder linked in docs/data-access/ai-evaluation-datasets-drive.md, originals on figshare), `ffmpeg -ar 16000 -ac 1` to WAV, then `python code/analyze_bowel.py`.
