"""单细胞表达点图加聚类树的 Python 绘图示例。"""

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
    from scipy.cluster.hierarchy import dendrogram, linkage

    rng = np.random.default_rng(83)

    cell_groups = np.repeat(["Cluster 1", "Cluster 2", "Cluster 3"], 24)
    genes = ["Gene A", "Gene B", "Gene C", "Gene D", "Gene E"]
    expression = pd.DataFrame(rng.poisson([0.3, 1.1, 0.7, 1.9, 0.2], (72, 5)), columns=genes)
    expression.loc[cell_groups == "Cluster 2", "Gene A"] += rng.binomial(1, 0.8, 24)
    mean = np.log1p(expression).groupby(cell_groups).mean()
    fraction = (expression > 0).groupby(cell_groups).mean()
    tree = linkage(mean.T.to_numpy(), method="average", metric="euclidean")
    fig, axes = plt.subplots(2, 1, height_ratios=[1, 3], figsize=(7, 4), layout="constrained")
    dendro = dendrogram(tree, ax=axes[0], no_labels=True, color_threshold=0)
    leaf_order = dendro["leaves"]
    axes[0].set_xticks([])
    ordered = mean.iloc[:, leaf_order]
    present = fraction[ordered.columns]
    row, column = np.indices(ordered.shape)
    dots = axes[1].scatter(column.ravel() * 10 + 5, row.ravel(),
                           s=300 * present.to_numpy().ravel(), c=ordered.to_numpy().ravel(), cmap="viridis")
    axes[1].set_xlim(axes[0].get_xlim())
    axes[1].set(xticks=10 * np.arange(len(genes)) + 5, xticklabels=list(ordered),
                yticks=range(len(ordered)), yticklabels=list(ordered.index))
    for percentage in [0.25, 0.5, 0.75]:
        axes[1].scatter([], [], s=300 * percentage, c="#999999", label=f"{percentage:.0%}")
    axes[1].legend(title="Detected", bbox_to_anchor=(1.02, 1))
    fig.colorbar(dots, ax=axes, label="Mean log1p(count)")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"expression_dotplot_with_tree.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
