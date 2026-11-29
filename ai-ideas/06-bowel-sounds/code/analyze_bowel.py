#!/usr/bin/env python3
"""ai-06: Can AI hear an ileus? Signal-level pilot on public bowel-sound recordings.

Data: figshare 28595741 (Bowel sounds signal; 4 subjects; WAV + Audacity
label tracks) plus 2 clips from figshare 25772346. Event classes: SB (single
burst/solitary clicks), MB (multiple burst/repeated clicks), CRS (continuous
random sound/crepitating sweeps), HS (harmonic sound/whistling sweeps),
NONE. Reference: arXiv:2502.15607 (ML benchmark on the same data).
Original WAVs were converted to 16 kHz mono MP3 for Drive; here re-encoded
to 16 kHz WAV.

This pilot: event census per class, event-rate per recording, and classic
spectral features per event (duration, RMS, spectral centroid, peak
frequency) to show the classes are separable on signal features alone -
the baseline a multimodal LLM would be benchmarked against.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import wavfile
from scipy import signal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent.parent
RESULTS, FIGS = HERE / "results", HERE / "figures"
RESULTS.mkdir(exist_ok=True)
FIGS.mkdir(exist_ok=True)
WAV = Path("/tmp/data/bowel")

KEEP = {"SB", "MB", "CRS", "HS"}
rows = []
for txt in sorted(Path("/downloads").glob("record_*.txt")):
    stem = txt.stem
    wav = WAV / f"{stem}.wav"
    if not wav.exists():
        continue
    sr, y = wavfile.read(wav)
    y = y.astype(float)
    y /= (np.abs(y).max() + 1e-9)
    dur_total = len(y) / sr
    for line in open(txt):
        parts = line.split()
        if len(parts) < 3:
            continue
        t0, t1, lab = float(parts[0]), float(parts[1]), parts[2]
        if lab not in KEEP:
            continue
        seg = y[int(t0 * sr):int(t1 * sr)]
        if len(seg) < 16:
            continue
        f, Pxx = signal.welch(seg, sr, nperseg=min(256, len(seg)))
        centroid = float((f * Pxx).sum() / (Pxx.sum() + 1e-12))
        peak = float(f[np.argmax(Pxx)])
        rows.append(dict(recording=stem, label=lab, t0=t0, t1=t1,
                         duration=t1 - t0, rms=float(np.sqrt((seg ** 2).mean())),
                         centroid_hz=centroid, peak_hz=peak))
df = pd.DataFrame(rows)
df.to_csv(RESULTS / "events.csv", index=False)

by_class = df.groupby("label").agg(
    n=("duration", "size"),
    dur_med=("duration", "median"), dur_iqr_lo=("duration", lambda s: s.quantile(.25)),
    dur_iqr_hi=("duration", lambda s: s.quantile(.75)),
    centroid_med=("centroid_hz", "median"), peak_med=("peak_hz", "median"),
    rms_med=("rms", "median"))
by_class.round(3).to_csv(RESULTS / "by_class.csv")

rec_rate = df[df.label.isin(["SB", "MB"])].groupby("recording").size()
rates = []
for txt in sorted(Path("/downloads").glob("record_*.txt")):
    wav = WAV / f"{txt.stem}.wav"
    if wav.exists():
        sr, y = wavfile.read(wav)
        rates.append(dict(recording=txt.stem, minutes=len(y) / sr / 60,
                          sb_mb_events=int(rec_rate.get(txt.stem, 0))))
rates = pd.DataFrame(rates)
rates["events_per_min"] = rates["sb_mb_events"] / rates["minutes"]
rates.round(2).to_csv(RESULTS / "event_rates.csv", index=False)

summ = dict(n_events=len(df), n_recordings=df.recording.nunique(),
            class_counts=df.label.value_counts().to_dict(),
            events_per_min_by_recording=rates.set_index("recording")["events_per_min"].round(1).to_dict(),
            by_class=by_class.round(3).to_dict("index"))
json.dump(summ, open(RESULTS / "summary.json", "w"), indent=2)

# Fig 1: spectrogram of the busiest 60 s with event markers
stem = df.recording.value_counts().index[0]
sr, y = wavfile.read(WAV / f"{stem}.wav")
y = y.astype(float) / (np.abs(y).max() + 1e-9)
sub = df[df.recording == stem]
best_t, best_n = 0, 0
for t0 in np.arange(0, len(y) / sr - 60, 10):
    n = ((sub.t0 >= t0) & (sub.t0 < t0 + 60)).sum()
    if n > best_n:
        best_t, best_n = t0, n
seg = y[int(best_t * sr):int((best_t + 60) * sr)]
f, t, Sxx = signal.spectrogram(seg, sr, nperseg=512, noverlap=384)
fig, ax = plt.subplots(figsize=(9, 3.5))
ax.pcolormesh(t + best_t, f, 10 * np.log10(Sxx + 1e-12), shading="auto", cmap="magma")
ax.set_ylim(0, 2000)
colors = {"SB": "#4daf4a", "MB": "#377eb8", "CRS": "#e41a1c", "HS": "#984ea3"}
win = sub[(sub.t0 >= best_t) & (sub.t0 < best_t + 60)]
for lab, grp in win.groupby("label"):
    ax.scatter(((grp.t0 + grp.t1) / 2), [1950] * len(grp), marker="v", s=14,
               color=colors[lab], label=lab)
ax.legend(ncol=4, fontsize=8, loc="lower right")
ax.set_xlabel("Time (s)"); ax.set_ylabel("Frequency (Hz)")
ax.set_title(f"Busiest 60 s of {stem}: {best_n} annotated events")
fig.tight_layout(); fig.savefig(FIGS / "fig1_spectrogram.png"); plt.close(fig)

# Fig 2: feature boxplots by class
fig, axes = plt.subplots(1, 3, figsize=(9, 3.2))
for ax, col, name in zip(axes, ["duration", "centroid_hz", "peak_hz"],
                         ["Duration (s)", "Spectral centroid (Hz)", "Peak frequency (Hz)"]):
    data = [df[df.label == c][col].values for c in ["SB", "MB", "CRS", "HS"]]
    bp = ax.boxplot(data, labels=["SB", "MB", "CRS", "HS"], showfliers=False)
    ax.set_title(name, fontsize=9)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.suptitle("Event features by bowel-sound class", y=1.02)
fig.tight_layout(); fig.savefig(FIGS / "fig2_features.png", bbox_inches="tight"); plt.close(fig)

# Fig 3: event rates
fig, ax = plt.subplots(figsize=(7, 3.5))
r = rates.sort_values("events_per_min")
ax.bar(r["recording"], r["events_per_min"], color="#4393c3")
ax.set_ylabel("SB+MB events per minute")
ax.set_title("Bowel-sound event rate per recording")
plt.setp(ax.get_xticklabels(), rotation=45, ha="right", fontsize=8)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "fig3_event_rates.png"); plt.close(fig)

print(json.dumps(summ, indent=2)[:1500])
