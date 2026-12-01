"""误差棒、点区间、线范围与交叉条的 Python 绘图示例。"""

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
    from matplotlib.patches import Rectangle

    index = np.arange(3)

    labels = ["Control", "Treatment A", "Treatment B"]

    estimates = np.array([2.5, 3.0, 3.3])

    lower = np.array([2.1, 2.5, 2.8])

    upper = np.array([2.9, 3.3, 3.9])

    fig, axes = plt.subplots(2, 2, figsize=(8, 6), layout="constrained")
    errors = [estimates - lower, upper - estimates]
    axes[0, 0].errorbar(estimates, index, xerr=errors, fmt="o", capsize=3)
    axes[0, 0].set_yticks(index, labels)
    axes[0, 1].vlines(index, lower, upper)
    axes[1, 0].errorbar(index, estimates, xerr=[0.12, 0.18, 0.15], yerr=errors,
                        fmt="o", capsize=3)
    for position, center, low, high in zip(index, estimates, lower, upper):
        axes[1, 1].add_patch(Rectangle((position - 0.19, low), 0.38, high - low,
                                       alpha=0.4, color="tab:blue"))
        axes[1, 1].hlines(center, position - 0.19, position + 0.19, color="black")
    axes[1, 1].autoscale()
    for axis in [axes[0, 1], *axes[1, :]]:
        axis.set_xticks(index, labels, rotation=12)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"error_bars_and_ranges.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
