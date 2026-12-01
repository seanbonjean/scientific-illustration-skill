"""双变量分级统计地图的 Python 绘图示例。"""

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
    from matplotlib.patches import Polygon, Rectangle

    polygons = [
        np.array([[0, 0], [2, 0], [1.8, 1.6], [0, 1.4]]),
        np.array([[2, 0], [4, 0], [4.1, 1.7], [1.8, 1.6]]),
        np.array([[0, 1.4], [1.8, 1.6], [2, 3], [0, 3.2]]),
        np.array([[1.8, 1.6], [4.1, 1.7], [3.8, 3.2], [2, 3]]),
    ]

    counts = np.array([12, 30, 18, 8])

    exposure = np.array([90, 120, 50, 80])

    rates = counts / exposure * 100

    other = np.array([7.0, 3.5, 6.8, 8.6])

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    palette = np.array([
        ["#e8e8e8", "#ace4e4", "#5ac8c8"],
        ["#dfb0d6", "#a5add3", "#5698b9"],
        ["#be64ac", "#8c62aa", "#3b4994"],
    ])
    rate_bins = [15, 25]
    index_bins = [5, 7]
    category_x = np.digitize(rates, rate_bins)
    category_y = np.digitize(other, index_bins)
    fig, (ax, key) = plt.subplots(1, 2, width_ratios=[3, 1], figsize=(8, 4),
                                  layout="constrained")
    outline(ax)
    ax.add_collection(PatchCollection([Polygon(region) for region in polygons],
                                      fc=palette[category_y, category_x], ec="white"))
    for row in range(3):
        for column in range(3):
            key.add_patch(Rectangle((column, row), 1, 1, facecolor=palette[row, column], ec="white"))
    key.set(xlim=(0, 3), ylim=(0, 3), aspect="equal", xlabel="Events per 100", ylabel="Index")
    key.set_xticks([0.5, 1.5, 2.5], ["<15", "15–<25", "≥25"])
    key.set_yticks([0.5, 1.5, 2.5], ["<5", "5–<7", "≥7"])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bivariate_choropleth.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
