"""直方图、重叠直方图与堆积直方图的 Python 绘图示例。"""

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

    fig, axes = plt.subplots(1, 3, figsize=(10, 3), layout="constrained")
    axes[0].hist(all_values, bins=edges, edgecolor="white")
    axes[0].set_ylabel("Count")
    for name, data in samples.items():
        axes[1].hist(data, bins=edges, histtype="step", density=True, label=name)
    axes[1].set_ylabel("Density")
    axes[1].legend()
    axes[2].hist(list(samples.values()), bins=edges, stacked=True, label=list(samples))
    axes[2].set_ylabel("Stacked count")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"histograms.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
