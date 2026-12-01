"""变形地图与面积比例地图的 Python 绘图示例。"""

import argparse
from pathlib import Path
import sys


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    parser.add_argument("--format", choices=('png', 'pdf', 'svg'), default="png")
    args = parser.parse_args()

    import matplotlib

    matplotlib.use("Agg")

    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

    import numpy as np
    import matplotlib.pyplot as plt
    from matplotlib.axes import Axes
    from matplotlib.collections import PatchCollection
    from matplotlib.patches import Polygon
    from flow_geometry import polygon_area

    polygons = [
        np.array([[0, 0], [2, 0], [1.8, 1.6], [0, 1.4]]),
        np.array([[2, 0], [4, 0], [4.1, 1.7], [1.8, 1.6]]),
        np.array([[0, 1.4], [1.8, 1.6], [2, 3], [0, 3.2]]),
        np.array([[1.8, 1.6], [4.1, 1.7], [3.8, 3.2], [2, 3]]),
    ]

    centers = np.array([polygon.mean(axis=0) for polygon in polygons])

    labels = np.array(["North Bay", "East Bay", "Upland", "Delta"])

    counts = np.array([12, 30, 18, 8])

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    target_areas = 0.5 * sum(map(polygon_area, polygons)) * counts / counts.sum()
    fig, ax = plt.subplots(layout="constrained")
    outline(ax)
    for polygon, center, goal, name in zip(polygons, centers, target_areas, labels):
        scale = np.sqrt(goal / polygon_area(polygon))
        transformed = center + scale * (polygon - center)
        ax.add_patch(Polygon(transformed, facecolor="#69bcb1", edgecolor="white"))
        ax.text(*center, name, ha="center", va="center", fontsize=8)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"area_cartogram.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
