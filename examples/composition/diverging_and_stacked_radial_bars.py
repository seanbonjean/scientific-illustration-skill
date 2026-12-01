"""环状柱状图、发散环状柱与极坐标堆叠柱的 Python 绘图示例。"""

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

    names = ["A", "B", "C", "D"]

    colors = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

    fig, axes = plt.subplots(1, 2, subplot_kw={"projection": "polar"},
                             figsize=(9, 4.5), layout="constrained")
    theta = np.array([0.0, 1.1, 3.0, 4.1])
    signed = np.array([1.7, -0.9, 2.5, -1.6])
    base = 3.0
    axes[0].bar(theta, abs(signed), bottom=base + np.minimum(signed, 0), width=0.58,
                color=np.where(signed >= 0, "#0072B2", "#D55E00"), edgecolor="0.2")
    axes[0].plot(np.linspace(0, 2 * np.pi, 361), [base] * 361, "--", color="0.25", lw=1)
    axes[0].set(yticks=[1, 3, 5], yticklabels=["−2", "0", "+2"], ylim=(0, 6))
    component = np.array([[1.0, 1.4, 2.3, 1.2], [0.9, 1.2, 0.7, 1.5], [0.9, 1.0, 1.3, 1.1]])
    for index, part in enumerate(component):
        axes[1].bar(theta, part, bottom=1 + component[:index].sum(axis=0), width=0.63,
                    label=f"Part {index + 1}", color=colors[index])
    axes[1].set(yticks=[1, 3, 5], yticklabels=["0", "2", "4"], ylim=(0, 6))
    axes[1].legend(loc="upper right", bbox_to_anchor=(1.25, 1.13), fontsize=8)
    for axis in axes:
        axis.set_xticks(theta, names)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"diverging_and_stacked_radial_bars.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
