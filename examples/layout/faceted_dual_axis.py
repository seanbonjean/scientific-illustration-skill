"""分面双轴散点或折线和辅助阴影的 Python 绘图示例。"""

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

    time = np.arange(5)

    fig, axes = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(8, 3.4),
                             layout="constrained")
    for index, axis in enumerate(axes):
        right = axis.twinx()
        primary = np.array([1.8, 2.1, 2.4, 2.3, 3.0]) + index * 0.2
        secondary = np.array([18, 24, 22, 19, 14]) + index * 2
        axis.axvspan(1.1, 2.7, fc="0.86", alpha=0.7)
        axis.plot(time, primary, "o-", color="#0072B2")
        right.scatter(time, secondary, marker="s", color="#D55E00")
        axis.set(xlabel="Time (h)", ylabel="Concentration (mg/L)", ylim=(0, 4), title=f"Site {index+1}")
        right.set(ylabel="Water flow (L/min)", ylim=(0, 32))
        axis.yaxis.label.set_color("#0072B2")
        right.yaxis.label.set_color("#D55E00")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"faceted_dual_axis.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
