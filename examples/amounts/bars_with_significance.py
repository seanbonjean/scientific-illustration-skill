"""统计柱和原始点加 Holm 校正显著性的 Python 绘图示例。"""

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
    from scipy import stats

    rng = np.random.default_rng(57)

    categories = ["Control", "Treatment A", "Treatment B"]

    group_codes = ["Low dose", "High dose"]

    positions = np.arange(len(categories))

    observations = pd.DataFrame(
        [(category, dose, value)
         for index, category in enumerate(categories)
         for offset, dose in enumerate(group_codes)
         for value in rng.normal(4 + index + 0.7 * offset, 0.6, 12)],
        columns=["category", "dose", "value"],
    )

    dose_subset = observations.loc[observations["dose"].eq("Low dose")]
    groups = [
        dose_subset.loc[dose_subset["category"].eq(category), "value"].to_numpy()
        for category in categories
    ]
    centers = np.array([data.mean() for data in groups])
    standard_deviations = np.array([data.std(ddof=1) for data in groups])
    comparisons = [(0, 1), (0, 2)]
    p_values = np.array([
        stats.ttest_ind(groups[left], groups[right], equal_var=False).pvalue
        for left, right in comparisons
    ])
    order = np.argsort(p_values)
    adjusted = np.empty_like(p_values)
    adjusted[order] = np.minimum(
        1, np.maximum.accumulate(p_values[order] * np.arange(len(p_values), 0, -1))
    )
    fig, (bar_ax, point_ax) = plt.subplots(1, 2, sharey=True, figsize=(9, 4.4),
                                           layout="constrained")
    bar_ax.bar(positions, centers, yerr=standard_deviations, capsize=4,
               color="#aad3de", ec="0.35")
    for position, data in zip(positions, groups):
        jitter = rng.uniform(-0.12, 0.12, len(data))
        point_ax.scatter(position + jitter, data, s=20, alpha=0.8)
    top = max(centers.max() + standard_deviations.max(), max(data.max() for data in groups))
    for axis in (bar_ax, point_ax):
        for step, ((left, right), p_value) in enumerate(zip(comparisons, adjusted)):
            height = top + 0.25 + 0.44 * step
            axis.plot([left, left, right, right], [height - 0.1, height, height, height - 0.1],
                      color="0.25", lw=1)
            axis.text((left + right) / 2, height + 0.06, f"Holm p={p_value:.3g}",
                      ha="center", va="bottom", fontsize=9)
        axis.set_xticks(positions, categories, rotation=15)
        axis.set_ylim(0, top + 1.15)
    bar_ax.set(ylabel="Response", title="Mean ± SD")
    point_ax.set_title("Individual observations")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bars_with_significance.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
