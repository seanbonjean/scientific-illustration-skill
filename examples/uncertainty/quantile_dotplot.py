"""分位数点图的 Python 绘图示例。"""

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

    estimates = np.array([2.5, 3.0, 3.3])

    draws = [rng.normal(mean, scale, 600) for mean, scale in zip(estimates, [0.22, 0.30, 0.25])]

    fig, ax = plt.subplots(layout="constrained")
    dot_count = 50
    probabilities = (np.arange(dot_count) + 0.5) / dot_count
    quantile_values = np.quantile(draws[1], probabilities)
    counts, edges = np.histogram(quantile_values, bins=16)
    centers = (edges[:-1] + edges[1:]) / 2
    for center, count in zip(centers, counts):
        ax.scatter([center] * count, np.arange(count) + 1, facecolor="tab:blue", edgecolor="0.2")
    ax.set(xlabel="Parameter (each dot represents 2%)", ylabel="Dot stack")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"quantile_dotplot.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
