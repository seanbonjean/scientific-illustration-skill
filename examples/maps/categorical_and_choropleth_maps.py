"""类型地图、分级统计地图与连续面色的 Python 绘图示例。"""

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
    from matplotlib.patches import Polygon

    polygons = [
        np.array([[0, 0], [2, 0], [1.8, 1.6], [0, 1.4]]),
        np.array([[2, 0], [4, 0], [4.1, 1.7], [1.8, 1.6]]),
        np.array([[0, 1.4], [1.8, 1.6], [2, 3], [0, 3.2]]),
        np.array([[1.8, 1.6], [4.1, 1.7], [3.8, 3.2], [2, 3]]),
    ]

    types = np.array(["Coastal", "Coastal", "Interior", "Interior"])

    counts = np.array([12, 30, 18, 8])

    exposure = np.array([90, 120, 50, 80])

    rates = counts / exposure * 100

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.6), layout="constrained")
    palette = {"Coastal": "#55A6A8", "Interior": "#D99E62"}
    for axis in axes:
        outline(axis)
    axes[0].add_collection(PatchCollection([Polygon(region) for region in polygons],
                                          fc=[palette[kind] for kind in types], ec="white"))
    axes[0].legend(handles=[mpl.patches.Patch(facecolor=color, label=name)
                            for name, color in palette.items()], loc="lower center", ncols=2)
    bounds = [0, 15, 25, 40]
    cmap = mpl.colors.ListedColormap(["#deebf7", "#9ecae1", "#3182bd"])
    interval_norm = mpl.colors.BoundaryNorm(bounds, cmap.N)
    intervals = PatchCollection([Polygon(region) for region in polygons],
                                cmap=cmap, norm=interval_norm, ec="white")
    intervals.set_array(rates)
    axes[1].add_collection(intervals)
    fig.colorbar(intervals, ax=axes[1], ticks=bounds, label="Events per 100")
    difference = rates - 20
    divergence = PatchCollection([Polygon(region) for region in polygons], cmap="RdBu_r",
                                 norm=mpl.colors.TwoSlopeNorm(vcenter=0, vmin=-20, vmax=20),
                                 ec="white")
    divergence.set_array(difference)
    axes[2].add_collection(divergence)
    fig.colorbar(divergence, ax=axes[2], label="Difference from 20 per 100")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"categorical_and_choropleth_maps.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
