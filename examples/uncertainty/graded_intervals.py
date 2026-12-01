"""分级误差棒与嵌套区间的 Python 绘图示例。"""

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

    index = np.arange(3)

    labels = ["Control", "Treatment A", "Treatment B"]

    estimates = np.array([2.5, 3.0, 3.3])

    draws = [rng.normal(mean, scale, 600) for mean, scale in zip(estimates, [0.22, 0.30, 0.25])]

    fig, ax = plt.subplots(layout="constrained")
    for mass, linewidth in [(0.95, 1.8), (0.80, 4), (0.50, 7)]:
        tail = (1 - mass) / 2
        bounds = np.quantile(draws, [tail, 1 - tail], axis=1)
        ax.hlines(index, *bounds, color="tab:blue", linewidth=linewidth, label=f"{mass:.0%}")
    ax.scatter(np.median(draws, axis=1), index, color="white", ec="black", zorder=3)
    ax.set(yticks=index, yticklabels=labels, xlabel="Parameter")
    ax.legend(title="Central intervals")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"graded_intervals.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
