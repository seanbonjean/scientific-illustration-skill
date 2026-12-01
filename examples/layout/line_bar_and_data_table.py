"""折线加柱形图与图表附数据表的 Python 绘图示例。"""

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

    categories = ["Start", "A", "B", "C", "End"]

    means = np.array([1.8, 2.4, 3.05, 3.22, 4.1])
    reference = np.array([2.0, 2.6, 3.0, 3.6, 4.0])
    valid_n = [25, 24, 24, 22, 22]
    fig, axes = plt.subplots(2, 1, height_ratios=[4, 1.4], figsize=(7, 4), layout="constrained")
    x = np.arange(len(categories)) + 0.5
    axes[0].bar(x, means, alpha=0.55, label="Observed")
    axes[0].plot(x, reference, "o--", color="#D55E00", label="Reference")
    axes[0].set(xlim=(0, len(x)), ylabel="Response", xticks=[])
    axes[0].legend()
    axes[1].set_axis_off()
    table = axes[1].table(cellText=[[f"{value:.2f}" for value in means], valid_n],
                         rowLabels=["Mean", "n"], colLabels=categories, cellLoc="center",
                         bbox=[0, 0, 1, 1])
    table.auto_set_font_size(False)
    table.set_fontsize(9)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"line_bar_and_data_table.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
