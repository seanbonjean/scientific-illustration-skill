"""显著性括号、数值 p、星号与 ns的 Python 绘图示例。"""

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
    from scipy import stats
    from matplotlib.axes import Axes

    rng = np.random.default_rng(39)

    index = np.arange(3)

    labels = ["Control", "Treatment A", "Treatment B"]

    estimates = np.array([2.5, 3.0, 3.3])

    def add_comparison(axis: Axes, left: float, right: float, height: float,
                       label: str, cap: float = 0.05) -> None:
        """Draw a bracket. axis is the target, left/right are x endpoints, height/cap set y geometry, label is the reported text."""
        axis.plot([left, left, right, right], [height - cap, height, height, height - cap],
                  color="0.15", linewidth=1)
        axis.annotate(label, ((left + right) / 2, height), xytext=(0, 3),
                      textcoords="offset points", ha="center", va="bottom")

    groups = [rng.normal(center, 0.45, 20) for center in estimates]
    comparisons = [(0, 1), (0, 2), (1, 2)]
    raw_p = np.array([stats.ttest_ind(groups[a], groups[b], equal_var=False).pvalue
                      for a, b in comparisons])
    order = np.argsort(raw_p)
    holm_p = np.empty_like(raw_p)
    holm_p[order] = np.minimum(1, np.maximum.accumulate(raw_p[order] * np.arange(len(raw_p), 0, -1)))
    fig, ax = plt.subplots(layout="constrained")
    ax.boxplot(groups, positions=index, showfliers=False)
    for position, values in zip(index, groups):
        ax.scatter(position + rng.uniform(-0.09, 0.09, len(values)), values, s=13)
    highest_point = max(np.max(values) for values in groups)
    for rank, ((left, right), p_value) in enumerate(zip(comparisons, holm_p)):
        end = highest_point + 0.18 + 0.22 * rank
        add_comparison(ax, left, right, end, f"adj. p={p_value:.2g}")
    ax.set_xticks(index, labels)
    ax.set_ylim(top=highest_point + 0.95)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"significance_brackets.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
