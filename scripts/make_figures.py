"""Optional. Rebuild the example plots and table rows with Python 3 + Matplotlib."""
from pathlib import Path
import random
from math import sqrt

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parents[1] / "figures"
OUT.mkdir(exist_ok=True)
SEED, N, BUDGET = 11079, 200, 40
TARGETS = [.005, .010, .020, .030, .050]
LABELS = [f"{t:.3f}"[1:] for t in TARGETS]
FOCUS = .020
RANGES = ["1–5", "6–10", "11–20", "21–40", "No hit"]
MARKS = ["o", "s", "^", "D", "v"]
INK = "#292336"
COLORS = ["#562695", "#7538C3", "#A27AD8", "#C8B1EB", "#EEE7F9"]
STROKES = ["#562695", "#7538C3", "#9B55C2", "#735FAA", "#39315A"]
DASH = ["-", "--", "-.", (0, (4, 1, 1, 1, 1, 1)), ":"]
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 6.5, "text.color": INK,
    "axes.labelcolor": INK, "axes.edgecolor": "#655181", "axes.linewidth": .5,
    "xtick.color": INK, "ytick.color": INK, "xtick.labelsize": 6, "ytick.labelsize": 6,
    "xtick.major.size": 2, "ytick.major.size": 2, "xtick.major.pad": 2,
    "ytick.major.pad": 2, "xtick.major.width": .45, "ytick.major.width": .45,
    "axes.labelpad": 2, "pdf.fonttype": 42,
})

# Each row is one complete run. Reuse the same observations at every tolerance.
rng = random.Random(SEED)
draws = [[rng.random() for _ in range(BUDGET)] for _ in range(N)]
loss = [[abs(x - .5) for x in row] for row in draws]


def first_hit(run, eps):
    return next((k for k, y in enumerate(run, 1) if y <= eps), BUDGET + 1)


hits = {e: [first_hit(row, e) for row in loss] for e in TARGETS}


def probability(eps, k):
    return 1 - (1 - 2 * eps) ** k


def fraction(eps, k):
    return sum(t <= k for t in hits[eps]) / N


def band(t):
    return sum(t > limit for limit in [5, 10, 20, 40])


def shares(eps):
    counts = [0] * 5
    for t in hits[eps]:
        counts[band(t)] += 1
    return [100 * n / N for n in counts]


def panels(titles, handles, legend_title):
    fig = plt.figure(figsize=(160 / 25.4, 51 / 25.4))
    axes = []
    for i, title in enumerate(titles):
        ax = fig.add_axes([.073 + .329*i, .18, .255, .575])
        ax.set_title("abc"[i] + "   " + title, loc="left", fontsize=7,
                     fontweight="bold", color=INK, pad=5)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#E3DAEE", linewidth=.4)
        axes.append(ax)
    head = Line2D([], [], color="none", label=legend_title)
    fig.legend(handles=[head, *handles], ncol=6, loc="upper center",
               bbox_to_anchor=(.482, 1.005), columnspacing=1.6,
               handlelength=1.8, handletextpad=.6, frameon=False, fontsize=6.8)
    return fig, axes


def save(fig, name):
    fig.savefig(OUT / name, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def plot_success():
    handles = [Line2D([], [], color=c, linestyle=d, lw=1.25, label=l)
               for c, d, l in zip(STROKES, DASH, LABELS)]
    fig, (a, b, c) = panels(["Hit probability", "Hit rate at 40", "Time to first hit"],
                             handles, "Target tolerance")
    steps = range(BUDGET + 1)
    for eps, color, style in zip(TARGETS, STROKES, DASH):
        a.plot(steps, [100 * probability(eps, k) for k in steps],
               ls=style, color=color, lw=1.25)
    a.set(xlim=(0, 40), xticks=range(0, 41, 10), xlabel="Evaluations",
          ylim=(0, 100), ylabel="Exact probability (%)")
    rates = [fraction(e, BUDGET) for e in TARGETS]
    errs = [100 * sqrt(p * (1-p) / N) for p in rates]
    b.bar(range(5), [100 * p for p in rates], yerr=errs, width=.67,
          color=COLORS, edgecolor=INK, linewidth=.4,
          error_kw={"ecolor": INK, "elinewidth": .6, "capsize": 1.8, "capthick": .6})
    b.set(ylim=(0, 106), yticks=range(0, 101, 20), ylabel="Simulated rate (%)")
    observations = [[t for t in hits[e] if t <= BUDGET] for e in TARGETS]
    jitter = random.Random(SEED + 1)  # For display only.
    box = c.boxplot(observations, positions=range(5), widths=.62,
                    patch_artist=True, showfliers=False, whis=(0, 100),
                    medianprops=dict(color=INK, lw=.9),
                    capprops=dict(color=INK, lw=.55),
                    whiskerprops=dict(color=INK, lw=.55))
    for i, rect in enumerate(box["boxes"]):
        rect.set(facecolor=matplotlib.colors.to_rgba(COLORS[i], .40), edgecolor=INK, lw=.5)
        dots = [i + jitter.uniform(-.28, .28) for _ in observations[i]]
        c.scatter(dots, observations[i], s=1.7, alpha=.60, color=STROKES[i],
                  linewidth=0, zorder=3)
    c.set(ylim=(-1, 42), yticks=[1, 10, 20, 30, 40], ylabel="Evaluation index")
    for ax in (b, c):
        ax.set_xticks(range(5), LABELS)
        ax.set(xlabel="Tolerance", xlim=(-.55, 4.55))
    save(fig, "success.pdf")


def plot_timing():
    handles = [Patch(facecolor=color, edgecolor=INK, lw=.4, label=label)
               for color, label in zip(COLORS, RANGES)]
    fig, (a, b, c) = panels(["First-hit shares", "Hits by evaluation", "Timing by tolerance"],
                             handles, "First hit")
    vals = shares(FOCUS)
    wedges, labels = a.pie(vals, colors=COLORS, startangle=90,
                           counterclock=False, labeldistance=.70,
                           labels=[f"{v:g}%" for v in vals],
                           textprops={"size": 6.2, "ha": "center", "va": "center"},
                           wedgeprops={"linewidth": .48, "edgecolor": "white"},
                           radius=1.17)
    for label in labels[:2]:
        label.set_color("white")
    for i in range(4):
        pts = [(t, run[t-1]) for t, run in zip(hits[FOCUS], loss) if band(t) == i]
        b.scatter(*zip(*pts), marker=MARKS[i], color=COLORS[i],
                  s=6.5, edgecolors=INK, lw=.25, alpha=.87)
    b.set(xlim=(0, 41), xticks=[1, 10, 20, 30, 40], xlabel="First hit",
          ylim=(-.0006, .0206), yticks=[0, .005, .01, .015, .02],
          yticklabels=["0", ".005", ".010", ".015", ".020"], ylabel="Loss at first hit")
    bottom = [0.] * 5
    for i in range(5):
        heights = [shares(e)[i] for e in TARGETS]
        c.bar(range(5), heights, bottom=bottom, width=.68,
              color=COLORS[i], edgecolor=INK, linewidth=.4)
        bottom = [x + y for x, y in zip(bottom, heights)]
    c.set_xticks(range(5), LABELS)
    c.set(xlim=(-.55, 4.55), ylim=(0, 100), xlabel="Tolerance", ylabel="Runs (%)")
    save(fig, "timing.pdf")


def write_tables():
    prefix = loss[0][:6]
    rows = [(r"Query $x_t$", draws[0][:6]), (r"Loss $y_t$", prefix),
            (r"\textbf{Best} $b_t$", [min(prefix[:k]) for k in range(1, 7)])]
    lines = [label + " & " + " & ".join(f"{x:.3f}" for x in row) + r" \\"
             for label, row in rows]
    (OUT / "trace-rows.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    lines = []
    for eps in TARGETS:
        row = [f"{eps:.3f}"]
        for k in [10, BUDGET]:
            row += [f"{100*func(eps, k):.1f}" for func in (probability, fraction)]
        if eps == FOCUS:
            lines.append(r"\rowcolor{BBOTint}")
            row = [r"\textbf{" + cell + "}" for cell in row]
        lines.append(" & ".join(row) + r" \\")
    (OUT / "success-rows.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    plot_success()
    plot_timing()
    write_tables()
    print("First-hit shares (%) at tolerance 0.020:", shares(FOCUS))
