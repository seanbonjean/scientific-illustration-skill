"""截断柱形图与断轴图的 Python 绘图示例。"""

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

    import numpy as np
    import matplotlib.pyplot as plt

    categories = ["Control", "Treatment A", "Treatment B"]

    positions = np.arange(len(categories))

    fig, (upper_ax, lower_ax) = plt.subplots(2, 1, sharex=True, figsize=(5.2, 4.0),
                                             height_ratios=[1, 2], layout="constrained")
    heights = [12, 86, 15]
    errors = [2, 5, 2]
    for axis in (upper_ax, lower_ax):
        axis.bar(positions, heights, yerr=errors, capsize=3)
    upper_ax.set_ylim(78, 96)
    lower_ax.set_ylim(0, 23)
    upper_ax.spines["bottom"].set_visible(False)
    lower_ax.spines["top"].set_visible(False)
    upper_ax.tick_params(bottom=False)
    for axis, edge in [(upper_ax, 0), (lower_ax, 1)]:
        axis.plot([0, 1], [edge, edge], marker=[(-1, -0.5), (1, 0.5)],
                  markersize=10, linestyle="none", color="0.25",
                  transform=axis.transAxes, clip_on=False)
    lower_ax.set_xticks(positions, categories)
    fig.supylabel("Response (units)")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"broken_axis_bars.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
