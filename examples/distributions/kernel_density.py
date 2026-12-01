"""核密度、分组密度、累积核密度与直方密度叠加的 Python 绘图示例。"""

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
    import seaborn as sns

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    frame = pd.DataFrame([(group, value) for group, data in samples.items() for value in data],
                         columns=["group", "value"])

    all_values = frame["value"].to_numpy()

    edges = np.histogram_bin_edges(all_values, bins="fd")

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), layout="constrained")
    sns.kdeplot(data=frame, x="value", hue="group", common_norm=False, fill=True,
                bw_adjust=0.9, alpha=0.25, ax=axes[0])
    sns.kdeplot(data=frame, x="value", hue="group", common_norm=False,
                cumulative=True, bw_adjust=0.9, ax=axes[1])
    axes[1].set_ylabel("Smoothed cumulative probability")
    axes[2].hist(all_values, bins=edges, density=True, alpha=0.25)
    sns.kdeplot(x=all_values, bw_adjust=0.9, ax=axes[2])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"kernel_density.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
