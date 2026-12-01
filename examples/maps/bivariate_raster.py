"""双变量栅格图的 Python 绘图示例。"""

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

    palette = np.array([
        ["#e8e8e8", "#ace4e4", "#5ac8c8"],
        ["#dfb0d6", "#a5add3", "#5698b9"],
        ["#be64ac", "#8c62aa", "#3b4994"],
    ])

    rate_bins = [15, 25]

    index_bins = [5, 7]

    x_grid = np.linspace(0.025, 3.975, 80)
    y_grid = np.linspace(0.025, 2.975, 60)
    xx, yy = np.meshgrid(x_grid, y_grid)
    first = 20 + 8 * np.sin(xx + yy)
    second = 6 + 1.9 * np.cos(xx - 1.2 * yy)
    first[(xx > 3.5) & (yy > 2.4)] = np.nan
    valid = np.isfinite(first) & np.isfinite(second)
    rows = np.digitize(second[valid], index_bins)
    columns = np.digitize(first[valid], rate_bins)
    picture = np.empty((*first.shape, 4))
    picture[:] = mpl.colors.to_rgba("#777777")
    picture[valid] = mpl.colors.to_rgba_array(palette[rows, columns])
    fig, (ax, key) = plt.subplots(1, 2, width_ratios=[3, 1.3], figsize=(7.5, 4),
                                  layout="constrained")
    ax.imshow(picture, origin="lower", extent=(0, 4, 0, 3), interpolation="nearest")
    ax.set(xlabel="Easting", ylabel="Northing", title="Bivariate raster")
    for row in range(3):
        for column in range(3):
            key.add_patch(Rectangle((column, row), 1, 1, facecolor=palette[row, column], ec="white"))
    key.set(xlim=(0, 3), ylim=(0, 3), aspect="equal", xlabel="Events per 100", ylabel="Index")
    key.set_xticks([0.5, 1.5, 2.5], ["<15", "15–<25", "≥25"])
    key.set_yticks([0.5, 1.5, 2.5], ["<5", "5–<7", "≥7"])
    key.legend(handles=[Rectangle((0, 0), 1, 1, fc="#777777", label="Missing")],
               loc="upper center", bbox_to_anchor=(0.5, -0.38), frameon=False)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bivariate_raster.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
