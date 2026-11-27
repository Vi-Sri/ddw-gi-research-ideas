"""Evaluation metrics for LLM extraction against a gold standard (ideas 16, 17).

Use on a chart-reviewed sample (e.g. 200 notes, two reviewers, adjudicated).
Reports per-class precision/recall, Cohen's kappa, confusion matrix and
bootstrap 95% CIs. Standard library plus numpy. Run with --demo for a synthetic example.
"""
import argparse
import numpy as np

def confusion(y_true, y_pred, labels):
    idx = {l: i for i, l in enumerate(labels)}
    m = np.zeros((len(labels), len(labels)), int)
    for t, p in zip(y_true, y_pred):
        m[idx[t], idx[p]] += 1
    return m

def kappa(m):
    n = m.sum()
    po = np.trace(m) / n
    pe = (m.sum(0) * m.sum(1)).sum() / n**2
    return (po - pe) / (1 - pe) if pe < 1 else 1.0

def prf(m):
    out = []
    for i in range(m.shape[0]):
        tp = m[i, i]; fp = m[:, i].sum() - tp; fn = m[i, :].sum() - tp
        p = tp / (tp + fp) if tp + fp else float("nan")
        r = tp / (tp + fn) if tp + fn else float("nan")
        out.append((p, r))
    return out

def bootstrap_ci(y_true, y_pred, labels, stat, n_boot=1000, seed=0):
    rng = np.random.default_rng(seed)
    y_true = np.asarray(y_true); y_pred = np.asarray(y_pred)
    vals = []
    for _ in range(n_boot):
        i = rng.integers(0, len(y_true), len(y_true))
        vals.append(stat(confusion(y_true[i], y_pred[i], labels)))
    return np.percentile(vals, [2.5, 97.5])

def report(y_true, y_pred, labels):
    m = confusion(y_true, y_pred, labels)
    acc = np.trace(m) / m.sum()
    lo, hi = bootstrap_ci(y_true, y_pred, labels, lambda c: np.trace(c) / c.sum())
    klo, khi = bootstrap_ci(y_true, y_pred, labels, kappa)
    print(f"n={m.sum()}  accuracy={acc:.3f} (95% CI {lo:.3f}-{hi:.3f})  kappa={kappa(m):.3f} ({klo:.3f}-{khi:.3f})")
    for l, (p, r) in zip(labels, prf(m)):
        print(f"  {l:<13} precision={p:.3f} recall={r:.3f}")
    return m

def synthetic(n=300, seed=1):
    labels = ["low", "intermediate", "high"]
    rng = np.random.default_rng(seed)
    truth = rng.choice(labels, n, p=[0.2, 0.35, 0.45])
    pred = truth.copy()
    flip = rng.random(n) < 0.12  # 12% extraction errors, mostly one step
    for i in np.where(flip)[0]:
        j = labels.index(truth[i]) + rng.choice([-1, 1])
        pred[i] = labels[min(max(j, 0), 2)]
    return truth, pred, labels

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    t, p, l = synthetic()
    print("Synthetic demo (not real data)")
    report(t, p, l)
