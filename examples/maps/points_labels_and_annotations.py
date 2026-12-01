"""点地图、文字地图与标注地图的 Python 绘图示例。"""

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
    from matplotlib.patches import Polygon
    from matplotlib import patheffects

    polygons = [
        np.array([[0, 0], [2, 0], [1.8, 1.6], [0, 1.4]]),
        np.array([[2, 0], [4, 0], [4.1, 1.7], [1.8, 1.6]]),
        np.array([[0, 1.4], [1.8, 1.6], [2, 3], [0, 3.2]]),
        np.array([[1.8, 1.6], [4.1, 1.7], [3.8, 3.2], [2, 3]]),
    ]

    centers = np.array([polygon.mean(axis=0) for polygon in polygons])

    labels = np.array(["North Bay", "East Bay", "Upland", "Delta"])

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.5), layout="constrained")
    for axis in axes:
        outline(axis)
    axes[0].scatter(*centers.T, color="tab:blue", s=25)
    for label, (px, py) in zip(labels, centers):
        axes[1].text(px, py, label, ha="center", va="center",
                     path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
    axes[2].scatter(*centers.T, s=17, color="0.45")
    axes[2].annotate("Sampling site", centers[1], xytext=(-12, 43),
                     textcoords="offset points", ha="center",
                     arrowprops={"arrowstyle": "->", "connectionstyle": "arc3,rad=.15"})

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"points_labels_and_annotations.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
