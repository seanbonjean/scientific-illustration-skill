"""各组内独立排序的分块聚类热图的 Python 绘图示例。"""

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
    import matplotlib as mpl
    from scipy.cluster.hierarchy import leaves_list, linkage

    rng = np.random.default_rng(23)

    matrix = pd.DataFrame(rng.normal(size=(9, 6)),
                          index=[f"S{i}" for i in range(9)], columns=[f"F{i}" for i in range(6)])

    groups = {"Cohort A": matrix.iloc[:5], "Cohort B": matrix.iloc[5:]}
    centered = matrix.sub(matrix.mean(axis=1), axis=0).div(matrix.std(axis=1), axis=0)
    limit = float(np.abs(centered.to_numpy()).max())
    norm = mpl.colors.TwoSlopeNorm(vmin=-limit, vcenter=0, vmax=limit)
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(6, 6),
                             height_ratios=[len(group) for group in groups.values()],
                             layout="constrained")
    for axis, (name, raw_group) in zip(axes, groups.items()):
        data = centered.loc[raw_group.index]
        order = leaves_list(linkage(data.to_numpy(), method="average", metric="euclidean"))
        sns.heatmap(data.iloc[order], cmap="RdBu_r", norm=norm, cbar=False, ax=axis)
        axis.set_title(name, loc="left")
    fig.colorbar(mpl.cm.ScalarMappable(norm=norm, cmap="RdBu_r"),
                 ax=axes, label="Row z-score")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"grouped_cluster_heatmap.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
