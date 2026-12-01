"""规则栅格、掩膜与等值线地图的 Python 绘图示例。"""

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

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    x_grid = np.linspace(0, 4, 70)
    y_grid = np.linspace(0, 3, 50)
    xx, yy = np.meshgrid(x_grid, y_grid)
    field = np.sin(xx) + np.cos(2 * yy)
    masked_field = np.ma.masked_where(((xx - 2.0) / 2.0)**2 + ((yy - 1.5) / 1.45)**2 > 1,
                                      field)
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    for axis in axes:
        outline(axis)
    pixels = axes[0].pcolormesh(xx, yy, masked_field, shading="nearest",
                                cmap="RdBu_r", vmin=-2, vmax=2)
    isopleths = axes[1].contourf(xx, yy, masked_field, levels=np.linspace(-2, 2, 11),
                                 cmap="RdBu_r")
    lines = axes[1].contour(xx, yy, masked_field, levels=[-1, 0, 1], colors="0.2", linewidths=0.65)
    axes[1].clabel(lines, fontsize=7)
    fig.colorbar(isopleths, ax=axes, label="Field value")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"raster_and_isopleth_maps.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
