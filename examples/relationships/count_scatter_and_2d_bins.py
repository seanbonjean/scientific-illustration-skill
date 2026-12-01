"""重复计数散点、二维直方图与六边形分箱的 Python 绘图示例。"""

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
    import pandas as pd
    import matplotlib.pyplot as plt
    from scipy.stats import binned_statistic_2d

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    fig, axes = plt.subplots(2, 2, figsize=(8, 6), layout="constrained")
    grouped = (points[["x", "y"]].round(0).value_counts()
               .rename("count").reset_index())
    axes[0, 0].scatter(grouped["x"], grouped["y"], s=14 * grouped["count"])
    axes[0, 0].set_title("Area proportional to count")
    histogram = axes[0, 1].hist2d(x, y, bins=18, cmin=1)
    fig.colorbar(histogram[3], ax=axes[0, 1], label="Count")
    hexagons = axes[1, 0].hexbin(x, y, gridsize=18, mincnt=1)
    fig.colorbar(hexagons, ax=axes[1, 0], label="Count")
    hex_mean = axes[1, 1].hexbin(x, y, C=z, reduce_C_function=np.mean, gridsize=12, mincnt=3)
    fig.colorbar(hex_mean, ax=axes[1, 1], label="Mean weight")
    rect_means = binned_statistic_2d(x, y, z, statistic="mean", bins=10)
    # Mask empty rectangular bins before plotting their means.
    # 绘制矩形分箱均值前屏蔽空格。
    rect_grid = np.ma.masked_invalid(rect_means.statistic.T)

    mean_figure, mean_axis = plt.subplots(figsize=(4.6, 4), layout="constrained")
    grid = mean_axis.pcolormesh(rect_means.x_edge, rect_means.y_edge, rect_grid, shading="flat")
    mean_figure.colorbar(grid, ax=mean_axis, label="Mean weight")
    mean_axis.set(xlabel="X", ylabel="Y", title="Mean per rectangular bin")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        for stem, figure in (
            ("count_scatter_and_2d_bins", fig),
            ("rectangular_bin_means", mean_figure),
        ):
            output = args.output_dir / f"{stem}.{args.format}"
            figure.savefig(output, dpi=170, facecolor="white")
            plt.close(figure)
            print(output.resolve())


if __name__ == "__main__":
    main()
