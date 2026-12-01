"""不对称和单侧柱状图误差棒的 Python 绘图示例。"""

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

    positions = np.arange(len(categories))

    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(8, 3.4), layout="constrained")
    estimates = np.array([4.2, 5.1, 5.6])
    lower, upper = np.array([[3.8, 4.7, 4.9], [4.5, 5.7, 6.2]])
    axes[0].bar(positions, estimates, yerr=[estimates - lower, upper - estimates], capsize=4)
    axes[0].set_ylabel("Estimate and interval")
    axes[1].bar(positions, estimates, yerr=[np.zeros_like(estimates), upper - estimates], capsize=4)
    axes[1].set_ylabel("Estimate and upper limit")
    for axis in axes:
        axis.set_xticks(positions, categories, rotation=16)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"asymmetric_bar_errors.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
