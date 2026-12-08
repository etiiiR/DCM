"""Generate the Data and Privacy slide illustrations with Matplotlib.

Run with `python3 DCM/figures/generate_figures.py` after installing matplotlib.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FixedLocator


HERE = Path(__file__).resolve().parent
INK = "#142944"
MUTED = "#435b78"
BLUE = "#275a97"
PALE = "#eaf2ff"
LINE = "#d3dfef"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 14,
    "text.color": INK,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.edgecolor": LINE,
})


def save(fig, name):
    fig.savefig(HERE / f"{name}.png", dpi=180, transparent=True)
    plt.close(fig)


def scaling_plot():
    scenarios = [
        ("100 × 100, 1 day", 100, 1, 1, 1),
        ("200 × 200, 1 day", 200, 1, 1, 1),
        ("7 days", 200, 7, 1, 1),
        ("1 year", 200, 365, 1, 1),
        ("20 vertical levels", 200, 365, 20, 1),
        ("1,000 runs", 200, 365, 20, 1000),
    ]
    outputs = [
        width**2 * days * 24 * levels * runs * 5 * 8
        for _, width, days, levels, runs in scenarios
    ]

    fig, ax = plt.subplots(figsize=(10, 3.65))
    fig.subplots_adjust(left=.224, right=.93, top=.97, bottom=.185)
    ax.set_xscale("log")
    ax.set_xlim(1e6, 1e15)
    ax.xaxis.set_major_locator(FixedLocator([1e6, 1e9, 1e12, 1e15]))
    ax.set_xticklabels(["1 MB", "1 GB", "1 TB", "1 PB"])
    ax.set_yticks(range(len(scenarios)), [row[0] for row in scenarios])
    ax.set_ylim(len(scenarios) - .48, -.53)
    ax.set_xlabel("Uncompressed output (log scale)", labelpad=9)
    ax.set_axisbelow(True)
    ax.grid(color=LINE)
    ax.tick_params(axis="both", which="both", length=0, pad=8)
    ax.scatter(outputs, range(len(outputs)), s=65, color=BLUE)
    for row, output in enumerate(outputs):
        size, unit = output / 1e6, "MB"
        for divisor, candidate in [(1e12, "TB"), (1e9, "GB")]:
            if output >= divisor:
                size, unit = output / divisor, candidate
                break
        ax.annotate(
            f"{size:.3g} {unit}", (output, row),
            xytext=(10, 0), textcoords="offset points",
            va="center", fontweight="bold",
        )
    save(fig, "data-output-scaling")


def locality_plot():
    generated_mb, uploaded_mb = 600, 12
    reduction = 1 - uploaded_mb / generated_mb

    fig, ax = plt.subplots(figsize=(10, 3.25))
    fig.subplots_adjust(left=.224, right=.936, top=.96, bottom=.20)
    ax.barh([1, 0], [generated_mb, uploaded_mb], height=.36, color=["#5384c1", BLUE])
    ax.set_yticks([1, 0], ["Generated locally", "Uploaded"])
    ax.set_xlim(0, 660)
    ax.set_ylim(-.48, 1.48)
    ax.set_xticks([0, 150, 300, 450, 600])
    ax.set_xlabel("Output volume (MB per run)", labelpad=9)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color=LINE)
    ax.tick_params(axis="both", length=0, pad=8)
    for row, volume in [(1, generated_mb), (0, uploaded_mb)]:
        ax.annotate(
            f"≈{volume} MB", (volume, row),
            xytext=(9, 0), textcoords="offset points",
            va="center", fontweight="bold",
        )
    ax.text(310, .07, f"≈{reduction:.0%}", color=BLUE, fontsize=30, fontweight="bold")
    ax.text(310, -.17, "less data to upload", color=MUTED, fontsize=14)
    save(fig, "cpdn-data-locality")


def diagram(height):
    fig, ax = plt.subplots(figsize=(10, height))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(0, 10), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def box(ax, x, y, width, height, face=PALE):
    ax.add_patch(FancyBboxPatch(
        (x, y), width, height,
        boxstyle="round,pad=0.025,rounding_size=0.12",
        facecolor=face, edgecolor=LINE, linewidth=1,
    ))


def archive_schematic():
    fig, ax = diagram(3.10)
    panels = [
        (.05, "Partitioning", "CPDN archive, 2006", [("A",), ("B",)]),
        (5.18, "Replication", "Illustrative replica layout", [("A", "B"), ("A", "B")]),
    ]
    partition_colours = {"A": "#2863a6", "B": "#415784"}
    for x, title, detail, partitions in panels:
        box(ax, x, .16, 4.76, 2.78)
        ax.text(x + .22, 2.67, title, va="top", fontweight="bold", fontsize=20)
        ax.text(x + .22, 2.16, detail, va="top", color=MUTED)
        for index, contents in enumerate(partitions, start=1):
            server_x = x + .23 + (index - 1) * 2.16
            box(ax, server_x, .43, 1.98, 1.24, face="#f7faff")
            ax.text(server_x + .16, 1.52, f"Server {index}", va="top", fontweight="bold")
            for offset, partition in enumerate(contents):
                tile_x = server_x + .17 + offset * .69
                box(ax, tile_x, .61, .53, .43, face=partition_colours[partition])
                ax.text(
                    tile_x + .265, .825, partition,
                    ha="center", va="center", color="white", fontweight="bold",
                )
    save(fig, "archive-partitioning-replication")


def volunteer_visibility():
    fig, ax = diagram(3.10)
    profiles = [
        (.05, "Public profile", ["Chosen account name", "Contribution summary", "Hardware details"]),
        (3.46, "Project operator", ["Registration email", "Account and credit links", "Host capabilities"]),
        (6.87, "Network observer", ["Connection endpoints", "Traffic timing"]),
    ]
    for x, title, items in profiles:
        box(ax, x, .24, 3.07, 2.58)
        ax.text(x + .19, 2.53, title, va="top", fontweight="bold", fontsize=16)
        for i, item in enumerate(items):
            ax.text(x + .19, 1.93 - .46 * i, item, va="top", color=MUTED, fontsize=13)
    save(fig, "privacy-volunteer-visibility")


def minimisation_schematic():
    fig, ax = diagram(3.10)
    records = [
        (.05, "Scientific catalogue", "Public research record", "Run ID, model version, outputs"),
        (5.18, "Participation services", "Restricted operational record", "Account, host capabilities, credit"),
    ]
    for x, title, access, fields in records:
        box(ax, x, 1.06, 4.76, 1.82)
        ax.text(x + .22, 2.63, title, va="top", fontweight="bold", fontsize=18)
        ax.text(x + .22, 2.10, access, va="top", color=BLUE, fontweight="bold", fontsize=13)
        ax.text(x + .22, 1.59, fields, va="top", color=MUTED)
    ax.text(5, .51, "Restrict access to the run–account mapping", ha="center", color=BLUE, fontweight="bold")
    save(fig, "privacy-data-minimisation")


def privacy_error_plot():
    epsilon = [.25, .5, 1, 2]
    expected_error = [1 / value for value in epsilon]
    fig, ax = plt.subplots(figsize=(10, 3.45))
    fig.subplots_adjust(left=.104, right=.963, top=.96, bottom=.24)
    ax.bar(range(len(epsilon)), expected_error, width=.55, color=["#2c5d99", "#4479b6", "#6592c7", "#90b2dc"])
    ax.set_xticks(range(len(epsilon)), [f"{value:g}" for value in epsilon])
    ax.set_xlabel("Privacy parameter ε (smaller gives stronger privacy)", labelpad=9)
    ax.set_ylabel("Mean absolute error\n(volunteers per region)", labelpad=10)
    ax.set_ylim(0, 4.65)
    ax.set_yticks([0, 1, 2, 3, 4])
    ax.tick_params(axis="both", length=0, pad=6)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=LINE)
    for index, error in enumerate(expected_error):
        ax.text(index, error + .13, f"{error:g}", ha="center", fontweight="bold")
    save(fig, "privacy-laplace-error")


if __name__ == "__main__":
    scaling_plot()
    locality_plot()
    archive_schematic()
    volunteer_visibility()
    minimisation_schematic()
    privacy_error_plot()
