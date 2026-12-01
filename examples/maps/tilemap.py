"""方格变形地图、网格地图和多面板的 Python 绘图示例。"""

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
    from matplotlib.patches import Rectangle

    labels = np.array(["North Bay", "East Bay", "Upland", "Delta"])

    counts = np.array([12, 30, 18, 8])

    exposure = np.array([90, 120, 50, 80])

    rates = counts / exposure * 100

    positions = [(0, 0), (1, 0), (0, 1), (1, 1)]
    cmap = mpl.colormaps["cividis"]
    norm = mpl.colors.Normalize(vmin=0, vmax=40)
    fig, axes = plt.subplots(1, 2, figsize=(7, 3.6), layout="constrained")
    for axis, estimates, title in zip(axes, [rates, 0.75 * rates], ["Period 1", "Period 2"]):
        for (column, row), estimate, name in zip(positions, estimates, labels):
            axis.add_patch(Rectangle((column, row), 1, 1, fc=cmap(norm(estimate)), ec="white", lw=2))
            axis.text(column + 0.5, row + 0.5, f"{name}\n{estimate:.1f}", ha="center", va="center",
                      color="white" if norm(estimate) < 0.47 else "black", fontsize=8)
        axis.set(xlim=(0, 2), ylim=(0, 2), aspect="equal", title=title)
        axis.set_axis_off()
    fig.colorbar(mpl.cm.ScalarMappable(norm=norm, cmap=cmap), ax=axes, label="Events per 100")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"tilemap.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
