"""散点矩阵、混合变量矩阵与交互矩阵的 Python 绘图示例。"""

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
    import seaborn as sns
    from scipy import stats
    from numpy.typing import NDArray

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    features = points[["x", "y", "weight"]].assign(extra=0.65 * y + rng.normal(size=len(x)))

    def correlation_label(x_values: NDArray, y_values: NDArray, **_style: object) -> None:
        """Add Pearson r for paired x_values and y_values. _style receives PairGrid styling."""
        axis = plt.gca()
        paired = np.isfinite(x_values) & np.isfinite(y_values)
        result = stats.pearsonr(x_values[paired], y_values[paired]).statistic
        axis.text(0.5, 0.5, f"r={result:.2f}", transform=axis.transAxes,
                  ha="center", va="center", fontsize=10)

    grid = sns.PairGrid(features, height=1.45, dropna=True)
    grid.map_lower(sns.scatterplot, s=13, alpha=0.55)
    grid.map_diag(sns.histplot, bins=12)
    grid.map_upper(correlation_label)
    fig, axes = plt.subplots(2, 2, figsize=(6, 5), layout="constrained")
    sns.histplot(data=points, x="x", ax=axes[0, 0])
    sns.countplot(data=points, x="group", ax=axes[1, 1])
    sns.boxplot(data=points, x="group", y="x", ax=axes[0, 1])
    sns.boxplot(data=points, x="x", y="group", ax=axes[1, 0])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        for stem, figure in (
            ("scatter_matrix", grid.figure),
            ("mixed_variable_matrix", fig),
        ):
            output = args.output_dir / f"{stem}.{args.format}"
            figure.savefig(output, dpi=170, facecolor="white")
            plt.close(figure)
            print(output.resolve())


if __name__ == "__main__":
    main()
