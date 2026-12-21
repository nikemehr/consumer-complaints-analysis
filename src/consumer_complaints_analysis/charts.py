"""Chart helpers for the consumer complaints analysis."""

import matplotlib.pyplot as plt

HIGHLIGHT = "#257de0"  # blue: the bars the chart is about
SECOND = "#f47230"     # orange: a second series, when there is one
MUTED = "#c4c4c4"      # gray: everything else
TEXT = "#191919"
TEXT_2 = "#666666"


def style_axes(ax):
    """Strip the clutter: no box, no x ticks, quiet y labels."""
    for side in ["top", "right", "bottom"]:
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(MUTED)
    ax.set_xticks([])
    ax.tick_params(axis="y", length=0, labelsize=9, labelcolor=TEXT)


def add_titles(fig, title, subtitle=None):
    """Title states the finding; subtitle says what is measured."""
    fig.text(0.01, 0.99, title, ha="left", va="top",
             fontsize=12, fontweight="bold", color=TEXT)
    if subtitle:
        fig.text(0.01, 0.99 - 0.35 / fig.get_figheight(), subtitle,
                 ha="left", va="top", fontsize=9, color=TEXT_2)


def hbar(labels, values, title, subtitle=None, highlight=None,
         fmt="{:.1f}%", path=None):
    """Horizontal bar chart, in the order given, one highlight color,
    values written at the end of each bar."""
    highlight = set(highlight or [])
    colors = [HIGHLIGHT if label in highlight else MUTED for label in labels]

    height = 0.42 * len(labels) + 1.3
    fig, ax = plt.subplots(figsize=(8, height))
    bars = ax.barh(labels, values, color=colors, height=0.62)
    ax.invert_yaxis()  # first item on top
    ax.set_xlim(0, max(values) * 1.15)  # room for the value labels

    for bar, value in zip(bars, values):
        ax.text(bar.get_width(), bar.get_y() + bar.get_height() / 2,
                " " + fmt.format(value), va="center", fontsize=9, color=TEXT)

    style_axes(ax)
    # Bold the highlighted labels too, so a bar of 0 still stands out
    for tick in ax.get_yticklabels():
        if tick.get_text() in highlight:
            tick.set_fontweight("bold")
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.75 / height))
    add_titles(fig, title, subtitle)
    if path:
        fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    return fig, ax