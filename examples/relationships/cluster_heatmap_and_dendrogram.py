"""聚类热图、树状图、标准化与分组注释的 Python 绘图示例。"""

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
    from scipy.cluster.hierarchy import dendrogram, fcluster, leaves_list, linkage

    rng = np.random.default_rng(23)

    matrix = pd.DataFrame(rng.normal(size=(9, 6)),
                          index=[f"S{i}" for i in range(9)], columns=[f"F{i}" for i in range(6)])

    row_groups = pd.Series(["A"] * 5 + ["B"] * 4, index=matrix.index)
    colors = row_groups.map({"A": "tab:blue", "B": "tab:orange"}).rename("Group")
    scaled = matrix.sub(matrix.mean(axis=1), axis=0).div(matrix.std(axis=1), axis=0)
    row_tree = linkage(scaled.to_numpy(), method="average", metric="euclidean")
    column_tree = linkage(scaled.to_numpy().T, method="average", metric="euclidean")
    cluster = sns.clustermap(scaled, row_linkage=row_tree, col_linkage=column_tree,
                             row_colors=colors, cmap="vlag", center=0, figsize=(6, 5),
                             cbar_kws={"label": "Row z-score"})
    row_partitions = fcluster(row_tree, t=3, criterion="maxclust")[leaves_list(row_tree)]
    column_partitions = fcluster(column_tree, t=2, criterion="maxclust")[leaves_list(column_tree)]
    for boundary in np.flatnonzero(np.diff(row_partitions)) + 1:
        cluster.ax_heatmap.axhline(boundary, color="white", linewidth=1.2)
    for boundary in np.flatnonzero(np.diff(column_partitions)) + 1:
        cluster.ax_heatmap.axvline(boundary, color="white", linewidth=1.2)
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.2), layout="constrained")
    for name, axis in zip(row_groups.unique(), axes):
        subset = matrix.loc[row_groups.eq(name)]
        tree = linkage(subset.to_numpy(), method="average", metric="euclidean")
        dendrogram(tree, labels=subset.index.tolist(), ax=axis, color_threshold=0)
        axis.set_title(f"Group {name}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        for stem, figure in (
            ("cluster_heatmap", cluster.figure),
            ("group_dendrograms", fig),
        ):
            output = args.output_dir / f"{stem}.{args.format}"
            figure.savefig(output, dpi=170, facecolor="white")
            plt.close(figure)
            print(output.resolve())


if __name__ == "__main__":
    main()
