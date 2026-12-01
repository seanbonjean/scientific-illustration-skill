"""固定特征顺序的单细胞表达点图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(83)

    cell_groups = np.repeat(["Cluster 1", "Cluster 2", "Cluster 3"], 24)
    genes = ["Gene A", "Gene B", "Gene C", "Gene D", "Gene E"]
    expression = pd.DataFrame(rng.poisson([0.3, 1.1, 0.7, 1.9, 0.2], (72, 5)), columns=genes)
    expression.loc[cell_groups == "Cluster 2", "Gene A"] += rng.binomial(1, 0.8, 24)
    means = np.log1p(expression).groupby(cell_groups).mean()
    fractions = (expression > 0).groupby(cell_groups).mean().loc[means.index, means.columns]
    rows, columns = np.indices(means.shape)
    fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
    dots = ax.scatter(columns.ravel(), rows.ravel(),
                      s=300 * fractions.to_numpy().ravel(), c=means.to_numpy().ravel(), cmap="viridis")
    ax.set(xticks=range(len(genes)), xticklabels=genes,
           yticks=range(len(means)), yticklabels=list(means.index),
           xlim=(-0.45, len(genes) - 0.55), ylim=(-0.45, len(means) - 0.55))
    for fraction in [0.25, 0.5, 0.75]:
        ax.scatter([], [], s=300 * fraction, color="0.55", label=f"{fraction:.0%}")
    ax.legend(title="Detected", loc="upper left", bbox_to_anchor=(1.03, 1))
    fig.colorbar(dots, ax=ax, location="bottom", label="Mean log1p(count)")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"expression_dotplot.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
