"""Build the vector plot and the numerical tables included directly by main.tex."""
import csv
from pathlib import Path
from statistics import mean, median, stdev, variance
from math import sqrt
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "paper" / "figures"


def data(name):
    with (HERE / (name + ".csv")).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def timing(rows, method, k, n=512, eps=None):
    cells = [r for r in rows if r["method"] == method and int(r["n"]) == n
             and int(r["k"]) == k and (eps is None or float(r["epsilon"]) == eps)]
    assert len(cells) in (5, 6)
    return median(float(r["seconds"]) * 1e6 / int(r["events"]) for r in cells)


def plot():
    base, sweep = data("results"), data("sensitivity")
    mpl.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#aab9c4",
                         "axes.labelcolor": "#233f5d", "text.color": "#15364b"})
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.1, 2.98), layout="constrained")
    ks = [2, 4, 6, 8]
    eps = [0.5, 1, 2, 4, 8, 16]
    methods = [("window_max", "Rolling scalar", "#ac4b1b", "s"),
               ("window_product", "Product", "#007c71", "o"),
               ("budget_product", "Strict product", "#4562a0", "^")]
    for ax in (a, b):
        ax.set_yscale("log")
        ax.grid(axis="y", alpha=.28)
        ax.set_axisbelow(True)
        ax.tick_params(length=3, colors="#40515c")
    for key, label, color, mark in methods:
        a.plot(ks, [timing(base, key, k) for k in ks], color=color, marker=mark,
               markersize=4.5, label=label)
        if key != "budget_product":
            b.plot(eps, [timing(sweep, key, 8, eps=e) for e in eps],
                   color=color, marker=mark, markersize=4.5, label=label)
    a.set_xticks(ks)
    a.set_xlabel("Participants per meeting")
    a.set_ylabel("Median µs per accepted meeting")
    a.set_title("A   Group size", loc="left", weight="bold", fontsize=10)
    a.legend(loc="upper left", frameon=False, fontsize=8)
    b.set_title("B   Refresh interval, groups of eight", loc="left", weight="bold", fontsize=10)
    b.set_xscale("log", base=2)
    b.set_xticks(eps, [str(e) for e in eps])
    b.set_xlabel(r"Window width in units of $1/(Lk)$")
    b.legend(loc="center left", frameon=False, fontsize=8)
    fig.savefig(OUT / "windows.pdf", metadata={"CreationDate": None, "Creator": "Matplotlib"})
    plt.close(fig)


def table(name, lines):
    (OUT / (name + ".tex")).write_text("".join(" & ".join(row) + r" \\" + "\n" for row in lines),
                                      encoding="utf8", newline="\n")


def tables():
    rows, lines = data("cohorts"), []
    for n, k in [(512, 2), (512, 4), (512, 8), (8192, 8), (65536, 8)]:
        vals = [f"{timing(rows, method, k, n):.2f}" if n != 65536 or method != "dp" else "---"
                for method in ("window_product", "cohort", "capped", "dp")]
        lines.append([str(n), str(k)] + vals)
    table("cohorts", lines)
    rows, lines = data("cavity"), []
    for method, name in [("direct", "Direct"), ("probe1", "Onefold"),
                         ("probe4", "Fourfold"), ("integrated4", "Fourfold, averaged")]:
        sample = [r for r in rows if r["method"] == method]
        x = [float(r["estimate"]) for r in sample]
        assert len(x) == 4000 and 0 <= min(x) <= max(x) <= 1
        time = mean(float(r["seconds"]) * 1e6 for r in sample)
        cost = variance(x) * time
        if method == "direct":
            ref = cost
        lines.append([name, f"{mean(x):.5f}", f"{stdev(x)/sqrt(len(x)):.5f}",
                      f"{time:.2f}", f"{ref/cost:.2f}"])
    table("survival", lines)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    plot()
    tables()
