"""单变量、双变量分面和多轴拼图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(44)

    time = np.arange(5)

    observed = pd.DataFrame(
        [(cohort, treatment, hour, unit, 1.5 + 0.55 * hour + 0.35 * cohort
          + 0.45 * (treatment == "Drug") + rng.normal(0, 0.40))
         for cohort in [1, 2, 3] for treatment in ["Placebo", "Drug"]
         for unit in range(10) for hour in time],
        columns=["site", "arm", "time", "unit", "response"],
    )

    facets = sns.relplot(data=observed, x="time", y="response", col="site", row="arm",
                         col_order=[1, 2, 3], row_order=["Placebo", "Drug"],
                         hue="arm", style="arm", height=2.1, aspect=1.1, s=18,
                         facet_kws={"sharex": True, "sharey": True})
    facets.set_axis_labels("Time", "Response")
    fig, axes = plt.subplot_mosaic([["wide", "right"], ["left", "right"]],
                                    width_ratios=[2, 1], figsize=(7, 4), layout="constrained")
    axes["wide"].plot(time, [2, 3, 4, 3, 5], "o-")
    axes["right"].barh(["A", "B"], [10, 6])
    axes["left"].scatter([0, 1, 2], [1, 4, 3])
    for panel, axis in zip("abc", axes.values()):
        axis.text(0.02, 0.97, panel, transform=axis.transAxes, va="top", fontweight="bold")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        for stem, figure in (
            ("facets", facets.figure),
            ("subplot_mosaic", fig),
        ):
            output = args.output_dir / f"{stem}.{args.format}"
            figure.savefig(output, dpi=170, facecolor="white")
            plt.close(figure)
            print(output.resolve())


if __name__ == "__main__":
    main()
