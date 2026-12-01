"""点密度地图、插值等值线与插值场的 Python 绘图示例。"""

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
    from scipy.interpolate import griddata
    from scipy.stats import gaussian_kde

    polygons = [
        np.array([[0, 0], [2, 0], [1.8, 1.6], [0, 1.4]]),
        np.array([[2, 0], [4, 0], [4.1, 1.7], [1.8, 1.6]]),
        np.array([[0, 1.4], [1.8, 1.6], [2, 3], [0, 3.2]]),
        np.array([[1.8, 1.6], [4.1, 1.7], [3.8, 3.2], [2, 3]]),
    ]

    rng = np.random.default_rng(19)

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    sample_xy = rng.uniform([0.25, 0.2], [3.78, 2.86], size=(60, 2))
    sample_signal = np.sin(sample_xy[:, 0]) - np.cos(sample_xy[:, 1])
    x_grid, y_grid = np.meshgrid(np.linspace(0, 4, 85), np.linspace(0, 3, 75))
    coordinates = np.vstack([x_grid.ravel(), y_grid.ravel()])
    density = gaussian_kde(sample_xy.T)(coordinates).reshape(x_grid.shape)
    interpolated = griddata(sample_xy, sample_signal, (x_grid, y_grid), method="linear")
    fig, axes = plt.subplots(1, 2, figsize=(8, 4), layout="constrained")
    for axis in axes:
        outline(axis)
        axis.scatter(*sample_xy.T, color="0.15", s=5, alpha=0.5, zorder=5)
    fill = axes[0].contourf(x_grid, y_grid, density, levels=9, cmap="Blues")
    fig.colorbar(fill, ax=axes[0], label="Estimated point density")
    contours = axes[1].contour(x_grid, y_grid, np.ma.masked_invalid(interpolated), levels=8)
    axes[1].clabel(contours, fmt="%.1f", fontsize=7)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"point_density_and_interpolation.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
