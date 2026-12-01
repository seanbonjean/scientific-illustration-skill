"""均值柱、纹理、误差棒和原始点的 Python 绘图示例。"""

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

    positions = np.arange(len(categories))

    observations = pd.DataFrame(
        [(category, dose, value)
         for index, category in enumerate(categories)
         for offset, dose in enumerate(group_codes)
         for value in rng.normal(4 + index + 0.7 * offset, 0.6, 12)],
        columns=["category", "dose", "value"],
    )

    fig, ax = plt.subplots(layout="constrained")
    width = 0.34
    for index, (dose, hatch) in enumerate(zip(group_codes, ["//", ".."])):
        dose_data = observations.loc[observations["dose"].eq(dose)]
        summary = dose_data.groupby("category")["value"].agg(["mean", "std", "size"]).reindex(categories)
        centers = positions + (index - 0.5) * width
        ax.bar(centers, summary["mean"], width, yerr=summary["std"],
               capsize=3, label=dose, edgecolor="0.2", hatch=hatch, alpha=0.5)
        for category, center in zip(categories, centers):
            points = dose_data.loc[dose_data["category"].eq(category), "value"].to_numpy()
            ax.scatter(center + rng.uniform(-0.08, 0.08, len(points)), points, s=14, color="0.25")
            ax.annotate(f'n={len(points)}', (center, 0), xytext=(0, 4),
                        textcoords="offset points", ha="center", fontsize=7)
    ax.set_xticks(positions, categories)
    ax.set_ylabel("Mean ± SD")
    ax.legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"summary_bars_with_raw_points.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
