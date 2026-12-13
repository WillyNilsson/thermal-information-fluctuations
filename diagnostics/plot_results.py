#!/usr/bin/env python3
"""Plot saved numerical examples; optional dependency: matplotlib."""
from pathlib import Path
import json
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "verification/thermal-diagnostics.json").read_text())
rows = data["fixed_marginal_counterexample"]["examples"]
x = [row["B"] for row in rows]
out = root / "figures"
out.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.labelcolor": "#243247",
    "text.color": "#17243a", "axes.edgecolor": "#a7b3c3",
})
fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.2))
axes[0].plot(x, [r["V_over_I"] for r in rows], "o-", lw=2.2,
             color="#b34824", label="Ordinary variance / information")
axes[0].plot(x, [r["canonical_V_over_I"] for r in rows], "s-", lw=2.2,
             color="#176b85", label="Canonical variance / information")
axes[0].set(title="The ratios separate", xlabel="Background parameter B",
            ylabel="Variance / mutual information", ylim=(0, 27))
axes[0].legend(frameon=False, loc="upper left", fontsize=9)
axes[1].plot(x, [math.log10(float(r["operator_norm_W"])) for r in rows],
             "o-", lw=2.2, color="#5b4e93", label="Interaction norm")
axes[1].plot(x, [math.log10(float(r["imaginary_time_supremum_upper_bounds"]["3"]))
                for r in rows], "s-", lw=2.2, color="#5c7c34",
             label="Imaginary-time upper bound, |t| <= 3")
axes[1].set(title="Absolute perturbations shrink", xlabel="Background parameter B",
            ylabel="Base-10 logarithm of norm")
axes[1].legend(frameon=False, loc="lower left", fontsize=9)
for ax in axes:
    ax.set_xticks(x)
    ax.grid(axis="y", alpha=.18)
fig.suptitle("Ordinary and canonical information fluctuations separate",
             fontsize=16, fontweight="bold", x=.09, ha="left")
fig.text(.09, .90, "Every plotted state is a faithful, separable two-qubit Gibbs state.",
         fontsize=11, color="#47566c")
fig.text(.09, .04,
         "650-digit evaluations of the illustrative choice theta = exp(-B²). "
         "The existence theorem uses a rigorous diagonal selection.",
         fontsize=9, color="#47566c")
fig.subplots_adjust(left=.09, right=.98, bottom=.17, top=.79, wspace=.28)
fig.savefig(out / "ordinary_canonical_separation.png", dpi=180)
fig.savefig(out / "ordinary_canonical_separation.pdf")
print("Wrote figures/ordinary_canonical_separation.png and .pdf")
