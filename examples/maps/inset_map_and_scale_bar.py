"""区位插图、大小子地图、地图拼接与定位元素的 Python 绘图示例。"""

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

    fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
    outline(ax)
    inside = ax.inset_axes([0.58, 0.55, 0.39, 0.41])
    outline(inside)
    inside.set(xlim=(1.75, 4.2), ylim=(1.55, 3.35))
    inside.scatter(*centers[3], color="tab:orange")
    ax.indicate_inset_zoom(inside, edgecolor="0.3")
    ax.set_title("Overview with detail")

    # The planar coordinates in this demo are kilometers with grid north toward +y.
    # 演示中的平面坐标单位是千米，格网北向沿 y 轴正方向。
    ax.plot([0.10, 1.10], [0.12, 0.12], color="0.2", lw=2, solid_capstyle="butt")
    ax.text(0.60, 0.19, "1 km", ha="center", fontsize=8)
    ax.annotate("N", xy=(0.18, 2.94), xytext=(0.18, 2.49), ha="center",
                arrowprops={"arrowstyle": "-|>", "color": "0.2"})

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"inset_map_and_scale_bar.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
