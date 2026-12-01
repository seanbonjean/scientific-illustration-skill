"""区域内柱形图、饼图和区域叠加比例符号的 Python 绘图示例。"""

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
    import matplotlib as mpl
    import matplotlib.pyplot as plt
    from matplotlib.axes import Axes
    from matplotlib.collections import PatchCollection
    from matplotlib.patches import Polygon, Rectangle
    from matplotlib.offsetbox import AnnotationBbox, DrawingArea
    from matplotlib.patches import Wedge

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

    fig, axes = plt.subplots(1, 2, figsize=(8, 4), layout="constrained")
    components = np.array([[8, 4, 3], [4, 8, 3], [2, 6, 11], [5, 9, 7]])
    colors = ["#0072B2", "#E69F00", "#009E73"]
    for axis in axes:
        outline(axis)
    for point, values in zip(centers, components):
        bars = DrawingArea(34, 30, 0, 0)
        for index, value in enumerate(values):
            bars.add_artist(Rectangle((3 + 9 * index, 0), 7, 25 * value / components.max(),
                                      facecolor=colors[index]))
        axes[0].add_artist(AnnotationBbox(bars, point, frameon=False, box_alignment=(0.5, 0)))
        disk = DrawingArea(46, 46, 0, 0)
        radius = 18 * np.sqrt(values.sum() / components.sum(axis=1).max())
        angles = np.r_[90, 90 + 360 * np.cumsum(values) / values.sum()]
        for index, (start, stop) in enumerate(zip(angles, angles[1:])):
            disk.add_artist(Wedge((23, 23), radius, start, stop, fc=colors[index], ec="white", lw=0.5))
        axes[1].add_artist(AnnotationBbox(disk, point, frameon=False))
    fig.legend(handles=[mpl.patches.Patch(facecolor=color, label=f"Component {i + 1}")
                        for i, color in enumerate(colors)], loc="outside lower center", ncols=3)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bar_and_pie_glyph_maps.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
