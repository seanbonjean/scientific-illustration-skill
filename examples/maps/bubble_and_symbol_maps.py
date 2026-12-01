"""气泡地图、比例符号与多样式点标记的 Python 绘图示例。"""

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

    centers = np.array([polygon.mean(axis=0) for polygon in polygons])

    types = np.array(["Coastal", "Coastal", "Interior", "Interior"])

    counts = np.array([12, 30, 18, 8])

    other = np.array([7.0, 3.5, 6.8, 8.6])

    def outline(axis: Axes) -> None:
        """Draw the demo region boundaries on axis, the target Matplotlib axes."""
        geometry = [Polygon(region, closed=True) for region in polygons]
        axis.add_collection(PatchCollection(geometry, fc="#F6F4EF", ec="0.65", linewidth=0.8))
        axis.set(xlim=(-0.25, 4.4), ylim=(-0.25, 3.6), aspect="equal")
        axis.set_axis_off()

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    for axis in axes:
        outline(axis)
    size_factor = 11
    axes[0].scatter(*centers.T, s=size_factor * counts, facecolor="#3182BD",
                    edgecolor="white", alpha=0.8)
    for value in [10, 20, 30]:
        axes[0].scatter([], [], s=size_factor * value, c="#3182BD", label=str(value))
    axes[0].legend(title="Count")
    norm = mpl.colors.TwoSlopeNorm(vmin=-3, vcenter=0, vmax=3)
    for kind, symbol in [("Coastal", "s"), ("Interior", "^")]:
        subset = types == kind
        layer = axes[1].scatter(*centers[subset].T, s=np.full(subset.sum(), 170),
                                c=other[subset] - 6, marker=symbol, norm=norm,
                                cmap="RdBu_r", ec="0.3", label=kind)
    axes[1].legend(loc="lower center")
    fig.colorbar(layer, ax=axes[1], label="Difference from reference")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bubble_and_symbol_maps.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
