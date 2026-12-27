"""Step 4. Draw the charts used in the memo and slides."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # Draw to files, not to a window
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent
CHARTS = ROOT / "outputs" / "charts"

INK, MUTED = "#14211C", "#52615A"
GREEN, NEUTRAL = "#0B6B4F", "#9AAAA2"
LINE = "#D5DDD8"


def minutes_text(minutes):
    """Large figures are our own rough arithmetic, so round them to the nearest 5: 199.8 becomes 200."""
    return f"{minutes:g}" if minutes < 20 else f"{5 * round(minutes / 5)}"


def new_chart(width, height, left, right, bottom, top):
    """A blank chart. Sizes are in inches, so text keeps its real size on a slide."""
    fig = plt.figure(figsize=(width, height))
    ax = fig.add_axes([left / width, bottom / height, (width - left - right) / width, (height - bottom - top) / height])
    ax.spines[:].set_visible(False)
    ax.patch.set_visible(False)
    ax.tick_params(length=0)
    ax.set_xticks([])
    return fig, ax


def save(fig, name):
    fig.savefig(CHARTS / name, dpi=200)
    plt.close(fig)


def label_axis(ax, text, y=-0.02):
    """The unit sits under the axis."""
    ax.annotate(text, (0, y), xycoords="axes fraction", va="top", fontsize=16, color=MUTED)


def draw_training_mentions(problem):
    """Question: which jobs' ads mention training?"""
    bars = [("Most exposed to AI", problem["training_mentions_high"]["value"]),
            ("Medium", problem["training_mentions_medium"]["value"]),
            ("Least exposed to AI", problem["training_mentions_low"]["value"])]
    fig, ax = new_chart(7.2, 4.4, left=2.35, right=0.9, bottom=0.8, top=0.05)
    ax.barh([name for name, _ in bars], [value for _, value in bars], height=0.56, color=[INK, NEUTRAL, NEUTRAL])
    for y, (_, value) in enumerate(bars):
        ax.text(value + 0.2, y, f"{value:g}%", va="center", fontsize=20, fontweight="bold")
    ax.invert_yaxis()
    ax.axvline(0, color=INK, linewidth=1)
    ax.set_xticks([0, 5, 10], ["0%", "5%", "10%"], fontsize=15, color=MUTED)
    label_axis(ax, "Share of US job ads that mention training", y=-0.11)
    save(fig, "training_mentions.png")


def value_by_minutes(results):
    """First-year value of the time saved, in dollars, for each published estimate and with other inputs at the base."""
    values = {case["value"]: case["benefit"] for case in results["one_at_a_time"] if case["input"] == "minutes_saved_per_week"}
    return {**values, results["base"]["values"]["minutes_saved_per_week"]: results["base"]["benefit"]}


def draw_value_and_cost(results):
    """Question: is the time saved worth more than the training costs? Everything is in dollars."""
    settings = results["inputs"]["minutes_saved_per_week"]["settings"]
    minutes = {s["source_id"]: s["value"] for s in settings}
    worth, cost = value_by_minutes(results), results["base"]["cost"]
    ranges = {row["source_id"]: (row["low_benefit"], row["high_benefit"]) for row in results["time_saved_ranges"]}
    range_text = {name: f"${low:,.0f} to ${high:,.0f}" for name, (low, high) in ranges.items()}
    rows = [("Teachers in Peru, randomized trial", "no extra minutes", "I3"),
            ("UK civil servants, adjusted", f"{minutes['I1']:g} minutes a week, 95% range {range_text['I2']}", "I1"),
            ("International survey, adjusted", f"about {minutes_text(minutes['I17'])} minutes, range about {range_text['I17']}", "I17"),
            ("Same survey, raw difference", f"about {minutes_text(minutes['I16'])} minutes a week", "I16")]
    fig, ax = new_chart(11.9, 4.1, left=4.8, right=1.5, bottom=0.75, top=0.42)
    for y, (who, how_much, source_id) in enumerate(rows):
        value = worth[minutes[source_id]]
        place = ax.get_position()
        fig.add_artist(plt.Line2D([0, 1], [place.y0 + place.height * (1 - (y + 1) / len(rows))] * 2, color=LINE,
                                  linewidth=1, zorder=0))
        beside = {"xycoords": ("axes fraction", "data"), "textcoords": "offset points"}
        ax.annotate(who, (0, y), xytext=(-4.75 * 72, 1), va="bottom", fontsize=17, fontweight="bold", **beside)
        ax.annotate(how_much, (0, y), xytext=(-4.75 * 72, -2), va="top", fontsize=15, color=MUTED, **beside)
        ax.scatter(value, y, s=130, color=GREEN if value > cost else INK, zorder=4, clip_on=False)
        # This label sits above its range and to the left of its dot, clear of the cost line
        before_line = 0.5 * cost < value < cost
        about = "About " if source_id in ("I16", "I17") else ""
        ax.annotate(f"{about}${value:,.0f}", (value, y), xytext=(-9, 5) if before_line else (11, 0),
                    textcoords="offset points", ha="right" if before_line else "left", va="bottom" if before_line else "center", fontsize=16, fontweight="bold", zorder=5)
    # Solid line: the range the study printed. Dotted line: an approximate range, read from a chart
    for y, source_id, style in [(1, "I2", "-"), (2, "I17", (0, (1.2, 1)))]:
        low, high = ranges[source_id]
        ax.plot([low, high], [y, y], color=INK, linewidth=3, linestyle=style, zorder=3)
        for end in (low, high):
            ax.plot([end, end], [y - 0.16, y + 0.16], color=INK, linewidth=2, zorder=3)
    ax.axvline(cost, color=INK, linewidth=2, linestyle=(0, (4, 3)), zorder=2)
    ax.annotate(f"Cost: ${cost:,.0f}", (cost, 1), xycoords=("data", "axes fraction"), xytext=(0, 6),
                textcoords="offset points", ha="center", va="bottom", fontsize=18, fontweight="bold")
    ax.set_xlim(0, 6000)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_yticks([])
    ax.set_xticks([0, 2000, 4000, 6000], ["$0", "$2,000", "$4,000", "$6,000"], fontsize=15, color=MUTED)
    label_axis(ax, "First-year value of time saved, per trained person", y=-0.13)
    save(fig, "value_and_cost.png")


def draw_combinations(results):
    """Question: how often does training pay back when all inputs vary? One square per combination."""
    groups = results["combinations"]["by_time_saved"]
    across = 4
    fig, ax = new_chart(11.9, 4.1, left=0.1, right=0.1, bottom=0.05, top=0.05)
    ax.set_yticks([])
    ax.set_aspect("equal")
    for number, group in enumerate(groups):
        left, paying = number * 6, group["number_paying_back"]
        down = -(-group["number_tested"] // across)
        for i in range(group["number_tested"]):
            filled = i < paying
            ax.add_patch(Rectangle((left + i % across, -(i // across)), 0.82, 0.82, linewidth=1.3,
                                   facecolor=GREEN if filled else "white", edgecolor=GREEN if filled else NEUTRAL))
        about = "About " if group["value"] >= 20 else ""
        middle = left + across / 2 - 0.09
        ax.text(middle, 2.25, f"{about}{minutes_text(group['value'])}", ha="center", fontsize=20, fontweight="bold")
        ax.text(middle, 1.35, "minutes a week", ha="center", fontsize=16, color=MUTED)
        ax.text(middle, -down + 0.1, f"{paying} of {group['number_tested']}", ha="center", fontsize=17, fontweight="bold")
    ax.set_xlim(-0.8, len(groups) * 6 - 1.2)
    ax.set_ylim(-8.1, 3.2)
    save(fig, "combinations.png")


def draw_what_matters(results):
    """Question: which input moves the result most? Bars run from the worst to the best published value."""
    base = results["base"]["back_per_dollar"]
    names = {"minutes_saved_per_week": "Extra time per week", "course_hours": "Course length",
             "learning_cost_per_hour": "Cost of an hour of learning", "share_used": "Saved time put to work",
             "license_per_year": "AI tool license"}
    changes = {}
    for case in results["one_at_a_time"]:
        changes.setdefault(case["input"], []).append(case)
    rows = []
    for name, cases in changes.items():
        cases.sort(key=lambda case: case["back_per_dollar"])
        rows.append((name, cases, min(base, cases[0]["back_per_dollar"]), max(base, cases[-1]["back_per_dollar"])))
    rows.sort(key=lambda row: row[2] - row[3])  # Widest bar first

    edge = 1.18  # Longer bars stop here, with an arrow and their real value
    fig, ax = new_chart(11.9, 4.5, left=3.1, right=2.85, bottom=0.75, top=0.42)
    for y, (name, cases, low, high) in enumerate(rows):
        ax.barh(y, min(high, edge) - low, left=low, height=0.5, color=NEUTRAL)
        ax.annotate(names[name], (0, y), xycoords=("axes fraction", "data"), xytext=(-3.05 * 72, 0),
                    textcoords="offset points", va="center", fontsize=17, fontweight="bold")
        ends = [case for case in (cases[0],) if case["back_per_dollar"] < base]
        ends += [case for case in (cases[-1],) if case["back_per_dollar"] > base]
        for case in ends:
            back = case["back_per_dollar"]
            setting = {"minutes_saved_per_week": lambda v: f"{minutes_text(v)} minutes", "course_hours": lambda v: f"{v:g} hours",
                       "learning_cost_per_hour": lambda v: f"${v:.2f}", "share_used": lambda v: f"{v:.0%}",
                       "license_per_year": lambda v: f"${v:,.0f}"}[name](case["value"])
            if back > edge:
                ax.scatter(edge + 0.012, y, s=330, marker=">", color=GREEN, zorder=4, clip_on=False)
                text, place = f"{setting}: about ${back:.2f}\n(off the scale)", edge + 0.02
            else:
                text, place = f"{setting}: ${back:.2f}", back
            ax.annotate(text, (place, y), xytext=(-7, 0) if back < base else (9, 0), textcoords="offset points", va="center",
                        ha="right" if back < base else "left", fontsize=16, annotation_clip=False,
                        fontweight="bold" if back > edge else "normal")
        for case in cases[1:-1]:
            if case["source_id"] == "I17":  # The adjusted estimate from the same survey is always shown with the raw one
                back = case["back_per_dollar"]
                ax.plot([back, back], [y - 0.25, y + 0.25], color=INK, linewidth=2.5)
                ax.annotate(f"{minutes_text(case['value'])} minutes: about ${back:.2f}", (back, y + 0.27), xytext=(0, -3),
                            textcoords="offset points", ha="center", va="top", fontsize=16,
                            bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})
    ax.axvline(base, color=INK, linewidth=2)
    ax.axvline(1, color=INK, linewidth=1.5, linestyle=(0, (4, 3)), zorder=0)
    for x, text in [(base, f"Base case: ${base:.2f}"), (1, "Break-even: $1.00")]:
        ax.annotate(text, (x, 1), xycoords=("data", "axes fraction"), xytext=(0, 6), textcoords="offset points", ha="center",
                    va="bottom", fontsize=16, fontweight="bold")
    ax.set_yticks([])
    ax.set_xlim(-0.34, edge)
    ax.set_ylim(len(rows) - 0.5, -0.6)
    ax.set_xticks([0, 0.5, 1], ["$0", "$0.50", "$1"], fontsize=15, color=MUTED)
    ax.annotate("Back in the first year for each $1 spent", (0, 0), xycoords=("data", "axes fraction"), xytext=(0, -26),
                textcoords="offset points", va="top", fontsize=16, color=MUTED)
    save(fig, "what_matters.png")


def main():
    results = json.loads((ROOT / "outputs" / "results.json").read_text())
    CHARTS.mkdir(parents=True, exist_ok=True)
    # Liberation Sans has the same letter widths as Arial and is common on Linux
    installed = set(font_manager.get_font_names())
    plt.rcParams.update({
        "font.family": [f for f in ("Arial", "Liberation Sans", "DejaVu Sans") if f in installed],
        "text.color": INK, "ytick.labelcolor": INK, "ytick.labelsize": 16,
        "text.parse_math": False,  # Treat $ as a dollar sign, not as a formula
    })
    draw_training_mentions(results["problem"])
    draw_value_and_cost(results)
    draw_combinations(results)
    draw_what_matters(results)
    print(f"Charts saved in {CHARTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
