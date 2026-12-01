"""矩形树图与分组边框的 Python 绘图示例。"""

import argparse
from pathlib import Path


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    parser.add_argument("--format", choices=('png', 'pdf', 'svg'), default="png")
    args = parser.parse_args()

    import matplotlib

    matplotlib.use("Agg")

    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    colors = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

    weights_by_group = {"North": [("A", 14), ("B", 11), ("C", 6)],
                        "South": [("D", 18), ("E", 12)],
                        "West": [("F", 13), ("G", 8), ("H", 11)]}
    overall = sum(weight for cluster in weights_by_group.values() for _, weight in cluster)
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    left = 0.0
    for (group, members), color in zip(weights_by_group.items(), colors):
        group_total = sum(value for _, value in members)
        group_width = group_total / overall
        bottom = 0.0
        for label, weight in members:
            height = weight / group_total
            ax.add_patch(Rectangle((left, bottom), group_width, height,
                                   fc=color, ec="white", lw=0.7, alpha=0.75))
            ax.text(left + group_width / 2, bottom + height / 2, f"{label} · {weight}",
                    va="center", ha="center", fontsize=9)
            bottom += height
        ax.add_patch(Rectangle((left, 0), group_width, 1, fill=False, ec="white", lw=2.5))
        ax.text(left + group_width / 2, 1.035, group, ha="center")
        left += group_width
    ax.set(xlim=(0, 1), ylim=(0, 1.12))
    ax.set_axis_off()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"rectangular_treemap.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
