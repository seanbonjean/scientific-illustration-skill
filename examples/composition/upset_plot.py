"""UpSet 交集图的 Python 绘图示例。"""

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
    from matplotlib.patches import Patch

    rng = np.random.default_rng(15)

    names = ["A", "B", "C", "D"]

    membership = pd.DataFrame(rng.random((120, 4)) < [0.52, 0.40, 0.30, 0.28], columns=names)
    patterns = membership.loc[membership.any(axis=1)].value_counts(sort=True)
    flags = np.array(patterns.index.tolist(), dtype=bool)
    columns = np.arange(len(patterns))
    fig, axes = plt.subplot_mosaic([["empty", "counts"], ["sizes", "matrix"]],
                                    width_ratios=[1, 4], height_ratios=[2, 1],
                                    figsize=(8, 4), layout="constrained")
    axes["empty"].set_axis_off()
    highlight = flags[:, 0] & flags[:, 2]
    axes["counts"].bar(columns, patterns.to_numpy(),
                       color=np.where(highlight, "tab:orange", "0.35"))
    axes["counts"].set(xticks=[], ylabel="Exact intersection")
    axes["counts"].legend(handles=[Patch(fc="tab:orange", label="Contains both A and C")], fontsize=8)
    axes["matrix"].sharex(axes["counts"])
    axes["sizes"].sharey(axes["matrix"])
    for column, pattern in zip(columns, flags):
        present = np.flatnonzero(pattern)
        axes["matrix"].scatter([column] * len(names), np.arange(len(names)), color="0.85", s=15)
        ink = "tab:orange" if highlight[column] else "0.15"
        axes["matrix"].plot([column] * len(present), present, "o-", color=ink, markersize=4)
    axes["matrix"].set(xticks=[], yticks=np.arange(len(names)), yticklabels=names)
    axes["sizes"].barh(np.arange(len(names)), membership.sum().to_numpy(), color="0.45")
    axes["sizes"].set_xlabel("Set size")
    axes["sizes"].tick_params(axis="y", labelleft=False)
    axes["sizes"].invert_xaxis()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"upset_plot.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
