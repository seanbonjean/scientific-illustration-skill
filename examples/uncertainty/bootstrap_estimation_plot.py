"""配对样本的均值差与自助分布的 Python 绘图示例。"""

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

    rng = np.random.default_rng(39)

    before = rng.normal(5, 0.7, 22)
    after = before + rng.normal(0.35, 0.4, before.size)
    difference = after - before
    resample = rng.integers(0, difference.size, (2000, difference.size))
    mean_draws = difference[resample].mean(axis=1)
    interval = np.quantile(mean_draws, [0.025, 0.975])
    fig, axes = plt.subplots(1, 2, figsize=(7, 3.5), layout="constrained")
    axes[0].plot([0, 1], np.vstack([before, after]), color="0.6", alpha=0.4)
    axes[0].scatter(np.zeros(len(before)), before, s=16)
    axes[0].scatter(np.ones(len(after)), after, s=16)
    axes[0].set(xticks=[0, 1], xticklabels=["Before", "After"], ylabel="Measured value")
    axes[1].hist(mean_draws, bins=25, density=True, alpha=0.5)
    axes[1].axvline(0, color="0.5", linestyle="--")
    axes[1].hlines(0, *interval, color="black", lw=3, label="95% bootstrap interval")
    axes[1].scatter(difference.mean(), 0, color="black", zorder=3)
    axes[1].set(xlabel="Mean paired difference", ylabel="Bootstrap density")
    axes[1].legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bootstrap_estimation_plot.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
