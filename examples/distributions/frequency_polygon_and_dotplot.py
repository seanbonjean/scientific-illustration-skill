"""频率多边形与分箱堆点图的 Python 绘图示例。"""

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
    import pandas as pd
    import matplotlib.pyplot as plt

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    frame = pd.DataFrame([(group, value) for group, data in samples.items() for value in data],
                         columns=["group", "value"])

    all_values = frame["value"].to_numpy()

    edges = np.histogram_bin_edges(all_values, bins="fd")

    fig, axes = plt.subplots(1, 2, layout="constrained")
    centers = (edges[:-1] + edges[1:]) / 2
    for group, data in samples.items():
        counts, _ = np.histogram(data, bins=edges)
        axes[0].plot(centers, counts, "o-", label=group)
    axes[0].legend()
    axes[0].set_ylabel("Bin count")
    counts, _ = np.histogram(samples["A"], bins=edges)
    for center, count in zip(centers, counts):
        axes[1].scatter(np.repeat(center, count), np.arange(1, count + 1), s=20)
    axes[1].set_ylabel("Stacked observations")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"frequency_polygon_and_dotplot.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
