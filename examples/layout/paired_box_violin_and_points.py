"""箱线、小提琴、抖动点和配对连接的 Python 绘图示例。"""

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

    rng = np.random.default_rng(44)

    before = rng.normal(2, 0.5, 24)
    after = before + rng.normal(0.45, 0.38, len(before))
    values = [before, after]
    offset = rng.uniform(-0.075, 0.075, len(before))
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), layout="constrained")
    p = stats.ttest_rel(after, before).pvalue
    for ax in axes:
        ax.plot(np.vstack([offset, 1 + offset]), np.vstack(values), color="0.65", alpha=0.5, lw=0.7)
        ax.scatter(offset, before, color="#0072B2", s=16, zorder=3)
        ax.scatter(1 + offset, after, color="#D55E00", s=16, zorder=3)
        ax.set(xticks=[0, 1], xticklabels=["Before", "After"], xlim=(-0.45, 1.45),
               ylim=(min(before.min(), after.min()) - 0.32, max(before.max(), after.max()) + 0.37))
        ax.set_title(f"Paired p={p:.2g}")
    axes[0].boxplot(values, positions=[0, 1], widths=0.24, showfliers=False, manage_ticks=False)
    axes[1].violinplot(values, positions=[0, 1], widths=0.54, showextrema=False)
    axes[1].boxplot(values, positions=[0, 1], widths=0.17, showfliers=False, manage_ticks=False)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"paired_box_violin_and_points.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
