"""面积图与堆叠面积图的 Python 绘图示例。"""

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

    time = np.arange(7)

    series = np.array([[2, 3, 4, 3, 5, 6, 7], [3, 2, 2, 4, 4, 5, 5], [2, 2, 2, 2, 3, 3, 4]])

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.2), layout="constrained")
    axes[0].fill_between(time, 0, series[0], color=colors[0], alpha=0.6)
    axes[1].stackplot(time, series, labels=names[:3], colors=colors[:3])
    axes[1].legend()
    shares = series / series.sum(axis=0, keepdims=True)
    axes[2].stackplot(time, shares * 100, colors=colors[:3])
    axes[2].set(ylabel="Share (%)", ylim=(0, 100))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"stacked_area.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
