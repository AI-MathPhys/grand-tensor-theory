"""Rebuild the two vector figures from closed forms and the checked run table."""
from math import exp, gamma, pi, sqrt
from statistics import fmean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

from check import DEGREES, HERE, cdf, read, series, validate

OUT = HERE.parent / "paper" / "figures"
NAVY, RUST, TEAL, GRAY = "#162e49", "#ad4215", "#00756e", "#596979"
plt.rcParams.update({"pdf.fonttype": 42, "font.size": 9, "text.color": NAVY,
                     "axes.labelcolor": NAVY, "axes.edgecolor": GRAY,
                     "xtick.color": GRAY, "ytick.color": GRAY,
                     "axes.spines.right": False, "axes.spines.top": False,
                     "legend.frameon": False, "legend.fontsize": 8})


def panels(left, right):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.85), layout="constrained")
    for ax, title in zip(axes, (left, right)):
        ax.set_title(title, loc="left", fontsize=10, color=NAVY, weight="bold", pad=9)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#dce3e9", linewidth=.65)
        ax.tick_params(length=3)
    return fig, axes


def save(fig, name):
    fig.savefig(OUT / (name + ".pdf"), metadata={"CreationDate": None,
                "Creator": "GTT-REN-014", "Title": name.replace("-", " ").title()})
    plt.close(fig)


def distinctions():
    fig, (a, b) = panels("(a)   Same mean gap", "(b)   Same gap distribution")
    c = 3*(gamma(4/3)/sqrt(pi/2))**3
    t = [j/100 for j in range(351)]
    a.plot(t, [exp(-x*x/2) for x in t], lw=2, color=NAVY, label="Rayleigh target")
    a.plot(t, [exp(-c*x**3/3) for x in t], lw=2, ls="--",
           color=RUST, label="Shared partner")
    a.set(xlabel="Gap length", ylabel="Survival probability", ylim=(0, 1.03), xlim=(0, 3.5))
    a.legend(loc="upper right", handlelength=1.8)
    lags = list(range(1, 11))
    b.plot(lags, [.8**2*.75**k/16 for k in lags], "o-", color=TEAL,
           lw=1.6, ms=4.5, label="Persistent mark")
    b.plot(lags, [0]*10, "--", lw=1.7, color=NAVY, label="Independent gaps")
    b.set(xlabel="Lag in events", ylabel="Covariance at the median",
          xticks=[1, 2, 4, 6, 8, 10], ylim=(-.002, .033), yticks=[0, .01, .02, .03])
    b.legend(loc="upper right", handlelength=1.8)
    save(fig, "gap-laws")


def comparison():
    rows = read(HERE / "runs.csv")
    validate(rows)
    fig, (a, b) = panels("(a)   Distribution error", "(b)   Short gaps")
    for ax, key in ((a, "median_ks"), (b, "early")):
        for rule, color, label, marker in (("additive", RUST, "Additive", "s"),
                                           ("product", TEAL, "Product", "o"),
                                           ("control", GRAY, "Exponential control", "^")):
            if rule == "control":
                if ax == b:
                    continue
                values = series(rows, "exp", "product", key)
            else:
                values = series(rows, "gamma", rule, key)
            means = list(map(fmean, values))
            ax.plot(range(4), means, color=color, lw=1.5, ls="--" if rule == "control"
                    else "-", marker=marker, markerfacecolor="white", markersize=5,
                    markeredgewidth=1.3, label=label)
            for j, group in enumerate(values):
                ax.scatter([j-.065, j, j+.065], group, s=6, color=color, zorder=5)
        ax.set(xlabel="Groups per node", xticks=range(4), xticklabels=DEGREES,
               ylim=(0, .19), xlim=(-.22, 3.22), yticks=[0, .04, .08, .12, .16])
    a.set_ylabel("Median node KS distance")
    b.set_ylabel("Fraction below 0.25")
    b.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    b.axhline(cdf(.25, True), lw=1.25, ls=":", color=NAVY, zorder=1, label="Gamma target")
    for ax in (a, b):
        ax.legend(loc="center", handlelength=2.2)
    save(fig, "regular-triples")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    distinctions()
    comparison()
