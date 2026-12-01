"""相关性矩阵、三角热图、气泡矩阵与显著性的 Python 绘图示例。"""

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
    from itertools import combinations

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    features = points[["x", "y", "weight"]].assign(extra=0.65 * y + rng.normal(size=len(x)))

    columns = list(features)
    correlation = features.corr(method="pearson")
    tested_pairs = list(combinations(columns, 2))
    p_values = [stats.pearsonr(*features[[first, second]].dropna().to_numpy().T).pvalue
                for first, second in tested_pairs]
    q_values = stats.false_discovery_control(p_values, method="bh")
    annotations = pd.DataFrame("", index=columns, columns=columns)
    for (first, second), q in zip(tested_pairs, q_values):
        label = f"{correlation.loc[first, second]:.2f}" + ("*" if q < 0.05 else "")
        annotations.loc[first, second] = label
        annotations.loc[second, first] = label
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    upper_or_diagonal = np.triu(np.ones(correlation.shape, dtype=bool))
    sns.heatmap(correlation, mask=upper_or_diagonal, cmap="RdBu_r", vmin=-1, vmax=1,
                annot=annotations, fmt="", square=True, ax=axes[0],
                cbar_kws={"label": "Pearson r"})
    for row, column in zip(*np.where(np.triu(np.ones(correlation.shape, dtype=bool), k=1))):
        axes[0].text(column + 0.5, row + 0.5, f"{correlation.iloc[row, column]:.2f}",
                     ha="center", va="center", fontsize=8, color="0.35")
    axes[0].set_title("* BH-adjusted p < 0.05")
    row, column = np.where(~upper_or_diagonal)
    coefficients = correlation.to_numpy()[row, column]
    circles = axes[1].scatter(column, row, s=370 * abs(coefficients), c=coefficients,
                              cmap="RdBu_r", vmin=-1, vmax=1)
    axes[1].set(xticks=range(len(columns)), xticklabels=columns,
                yticks=range(len(columns)), yticklabels=columns, aspect="equal")
    axes[1].invert_yaxis()
    fig.colorbar(circles, ax=axes[1], label="Pearson r")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"correlation_heatmaps.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
