"""分组柱、堆积柱与百分比堆积柱的 Python 绘图示例。"""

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
    import matplotlib.pyplot as plt

    categories = ["Control", "Treatment A", "Treatment B"]

    group_codes = ["Low dose", "High dose"]

    totals = np.array([[7, 5], [13, 4], [10, 8]])

    positions = np.arange(len(categories))

    fig, axes = plt.subplots(2, 3, figsize=(11, 6.5), layout="constrained")
    width = 0.32
    shares = totals / totals.sum(axis=1, keepdims=True) * 100
    for index, group in enumerate(group_codes):
        centers = positions + (index - 0.5) * width
        axes[0, 0].bar(centers, totals[:, index], width, label=group)
        axes[1, 0].barh(centers, totals[:, index], width)
        previous = totals[:, :index].sum(axis=1)
        axes[0, 1].bar(positions, totals[:, index], bottom=previous)
        axes[1, 1].barh(positions, totals[:, index], left=previous)
        previous_share = shares[:, :index].sum(axis=1)
        axes[0, 2].bar(positions, shares[:, index], bottom=previous_share)
        axes[1, 2].barh(positions, shares[:, index], left=previous_share)
    for index, title in enumerate(["Grouped", "Stacked counts", "Stacked shares"]):
        axes[0, index].set_title(title)
    for axis in axes[0]:
        axis.set_xticks(positions, categories, rotation=17)
    for axis in axes[1]:
        axis.set_yticks(positions, categories)
    axes[0, 2].set(ylim=(0, 100), ylabel="Share (%)")
    axes[1, 2].set(xlim=(0, 100), xlabel="Share (%)")
    axes[0, 0].legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"grouped_and_stacked_bars.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
