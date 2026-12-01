"""连接线地图、弧线、方向和多类别流向的 Python 绘图示例。"""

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
    from matplotlib.axes import Axes
    from matplotlib.collections import PatchCollection
    from matplotlib.patches import Polygon, FancyArrowPatch
    from matplotlib.lines import Line2D

    polygons = [
        np.array([[0, 0], [2, 0], [1.8, 1.6], [0, 1.4]]),
        np.array([[2, 0], [4, 0], [4.1, 1.7], [1.8, 1.6]]),
        np.array([[0, 1.4], [1.8, 1.6], [2, 3], [0, 3.2]]),
        np.array([[1.8, 1.6], [4.1, 1.7], [3.8, 3.2], [2, 3]]),
    ]

    centers = np.array([polygon.mean(axis=0) for polygon in polygons])

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    fig, ax = plt.subplots(layout="constrained")
    outline(ax)
    links = [(0, 1, 5, "Route A"), (0, 3, 10, "Route A"),
             (2, 3, 7, "Route B"), (1, 0, 3, "Route B")]
    for start, end, weight, route in links:
        is_primary = route == "Route A"
        arrow = FancyArrowPatch(centers[start], centers[end], connectionstyle="arc3,rad=.23",
                                arrowstyle="-|>", mutation_scale=10, shrinkA=5, shrinkB=5,
                                linewidth=weight * 0.26, linestyle="-" if is_primary else "--",
                                color="tab:blue" if is_primary else "tab:orange")
        ax.add_patch(arrow)
    ax.scatter(*centers.T, s=18, color="0.2", zorder=3)
    ax.legend(handles=[Line2D([], [], color="tab:blue", label="Route A"),
                       Line2D([], [], color="tab:orange", ls="--", label="Route B")])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"flow_lines.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
