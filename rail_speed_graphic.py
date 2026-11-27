"""Create a publication-ready high-speed rail graphic with Matplotlib."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


BACKGROUND = "#f8f7f3"
INK = "#172b36"
MUTED = "#546770"
GRID = "#d9dfdd"
TEST = "#8198a0"
SERVICE = "#007d77"

# The first two speeds are records from tests; the last is a service maximum.
speeds = [
    ("Japan  /  L0 maglev", "TEST RECORD  ·  2015", 603, TEST, "603"),
    ("France  /  modified TGV", "TEST RECORD  ·  2007", 574.8, TEST, "574.8"),
    ("China  /  CR400", "PASSENGER SERVICE  ·  UP TO", 350, SERVICE, "350"),
]

fig = plt.figure(figsize=(10, 10), facecolor=BACKGROUND)
fig.text(0.09, 0.944, "RAIL  /  THE NUMBERS", color=SERVICE, fontsize=11, weight="bold")
fig.text(0.09, 0.891, "How fast can trains go?", color=INK, fontsize=30, weight="bold")
fig.text(
    0.09,
    0.852,
    "Record tests and everyday passenger services are not the same.",
    color=MUTED,
    fontsize=13,
)

# All three marks share the same zero-based scale, in kilometres per hour.
ax = fig.add_axes([0.09, 0.37, 0.82, 0.405], facecolor=BACKGROUND)
ax.set_xlim(0, 650)
ax.set_ylim(-0.2, 3.05)
ax.set_axisbelow(True)
ax.xaxis.set_major_locator(MultipleLocator(100))
ax.grid(axis="x", color=GRID, linewidth=0.8)
ax.set_yticks([])
ax.tick_params(axis="x", colors=MUTED, labelsize=10, length=0, pad=9)
for spine in ax.spines.values():
    spine.set_visible(False)

for (label, context, speed, color, value), y in zip(speeds, [2.4, 1.4, 0.4]):
    ax.text(0, y + 0.39, label, fontsize=15, color=INK, weight="bold", va="center")
    ax.text(0, y + 0.17, context, fontsize=9, color=MUTED, weight="bold", va="center")
    ax.barh(y - 0.1, speed, height=0.075, color=color, align="center")
    ax.scatter(speed, y - 0.1, s=90, color=color, zorder=3)
    ax.annotate(
        value,
        (speed, y - 0.1),
        xytext=(0, 12),
        textcoords="offset points",
        ha="center",
        va="bottom",
        color=INK,
        fontsize=15,
        weight="bold",
    )

fig.text(0.91, 0.337, "km/h", color=MUTED, fontsize=10, ha="right")
fig.add_artist(plt.Line2D([0.09, 0.91], [0.304, 0.304], color=GRID, linewidth=1))
fig.text(0.09, 0.273, "NETWORK SIZE", color=SERVICE, fontsize=10, weight="bold")
fig.text(0.09, 0.230, "50,400 km", color=INK, fontsize=22, weight="bold")
fig.text(0.09, 0.205, "China  ·  end of 2025", color=MUTED, fontsize=11)
fig.text(0.53, 0.230, "~4,000 km", color=INK, fontsize=22, weight="bold")
fig.text(0.53, 0.205, "Spain  ·  2024 atlas", color=MUTED, fontsize=11)
fig.text(
    0.09,
    0.162,
    "Network figures use different dates and sources.",
    color=MUTED,
    fontsize=10,
)
fig.add_artist(plt.Line2D([0.09, 0.91], [0.139, 0.139], color=GRID, linewidth=1))
fig.text(
    0.09,
    0.112,
    "Sources: SNCF Archives · Guinness World Records · China Daily",
    color=MUTED,
    fontsize=9,
)
fig.text(
    0.09,
    0.093,
    "China State Railway Group / China Daily · UIC / Spanish Railway Foundation",
    color=MUTED,
    fontsize=9,
)
fig.text(
    0.09,
    0.066,
    "Test records are not passenger-service speeds. Data checked 26 Nov 2026.",
    color=MUTED,
    fontsize=9,
)

output = Path(__file__).with_name("rail_speeds_editorial.png")
fig.savefig(output, dpi=160, facecolor=BACKGROUND)
plt.close(fig)
print(f"Saved {output}")
