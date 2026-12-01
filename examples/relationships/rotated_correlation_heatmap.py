"""旋转三角相关热图的 Python 绘图示例。"""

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
    from scipy.cluster.hierarchy import leaves_list, linkage
    from scipy.spatial.distance import squareform

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    features = points[["x", "y", "weight"]].assign(extra=0.65 * y + rng.normal(size=len(x)))

    correlation = features.corr().to_numpy()
    distance = (1 - correlation).clip(0)
    ordering = leaves_list(linkage(squareform(distance, checks=False), method="average"))
    ordered = correlation[np.ix_(ordering, ordering)]
    labels = np.asarray(features.columns)[ordering]
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    n = len(labels)
    column, row = np.meshgrid(np.arange(n + 1), np.arange(n + 1))
    rotated_x = (column + row) / np.sqrt(2)
    rotated_y = (column - row) / np.sqrt(2)
    for axis, mask in zip(axes, [np.tril(np.ones((n, n), bool), k=-1),
                                 np.triu(np.ones((n, n), bool), k=1)]):
        image = axis.pcolormesh(rotated_x, rotated_y, np.ma.array(ordered, mask=mask),
                                cmap="RdBu_r", vmin=-1, vmax=1, shading="flat")
        for index, name in enumerate(labels):
            axis.text((2 * index + 1) / np.sqrt(2), 0, name, rotation=45,
                      ha="center", va="center", fontsize=8,
                      bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85})
        for row_index, col_index in zip(*np.where(~mask & ~np.eye(n, dtype=bool))):
            center_x = (col_index + row_index + 1) / np.sqrt(2)
            center_y = (col_index - row_index) / np.sqrt(2)
            value = ordered[row_index, col_index]
            ink = "white" if abs(value) > 0.62 else "0.15"
            axis.text(center_x, center_y, f"{value:.2f}", color=ink, ha="center", va="center", fontsize=8)
        axis.set_aspect("equal")
        axis.set_axis_off()
    fig.colorbar(image, ax=axes, label="Pearson r")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"rotated_correlation_heatmap.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
