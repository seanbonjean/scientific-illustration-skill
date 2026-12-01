"""柱形图、水平条形图与计数图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(57)

    categories = ["Control", "Treatment A", "Treatment B"]

    group_codes = ["Low dose", "High dose"]

    values = np.array([7, 13, 10])

    observations = pd.DataFrame(
        [(category, dose, value)
         for index, category in enumerate(categories)
         for offset, dose in enumerate(group_codes)
         for value in rng.normal(4 + index + 0.7 * offset, 0.6, 12)],
        columns=["category", "dose", "value"],
    )

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.2), layout="constrained")
    bars = axes[0].bar(categories, values)
    axes[0].bar_label(bars, padding=3)
    ordering = np.argsort(values)
    axes[1].barh(np.array(categories)[ordering], values[ordering])
    counts = observations["category"].value_counts().reindex(categories, fill_value=0)
    axes[2].bar(counts.index, counts.to_numpy())
    for axis in axes[::2]:
        axis.tick_params(axis="x", labelrotation=20)
    axes[2].set_ylabel("Number of observations")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bars_and_counts.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
