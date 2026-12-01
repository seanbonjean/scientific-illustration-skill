"""配对散点图、斜率图和前后连接的 Python 绘图示例。"""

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

    rng = np.random.default_rng(23)

    baseline = rng.normal(4, 0.8, 12)
    followup = baseline + rng.normal(0.3, 0.45, len(baseline))
    limits = [min(baseline.min(), followup.min()) - 0.2, max(baseline.max(), followup.max()) + 0.2]
    fig, axes = plt.subplots(1, 2, layout="constrained")
    axes[0].scatter(baseline, followup)
    axes[0].plot(limits, limits, "--", color="0.45")
    axes[0].set(xlim=limits, ylim=limits, xlabel="Before", ylabel="After", aspect="equal")
    for before, after in zip(baseline, followup):
        axes[1].plot([0, 1], [before, after], "o-", alpha=0.45)
    axes[1].set(xticks=[0, 1], xticklabels=["Before", "After"], ylabel="Measured value")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"paired_scatter_and_slope.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
