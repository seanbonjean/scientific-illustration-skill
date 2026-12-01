"""分面回归趋势、置信带与统计标签的 Python 绘图示例。"""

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
    from scipy import stats

    rng = np.random.default_rng(44)

    time = np.arange(5)

    observed = pd.DataFrame(
        [(cohort, treatment, hour, unit, 1.5 + 0.55 * hour + 0.35 * cohort
          + 0.45 * (treatment == "Drug") + rng.normal(0, 0.40))
         for cohort in [1, 2, 3] for treatment in ["Placebo", "Drug"]
         for unit in range(10) for hour in time],
        columns=["site", "arm", "time", "unit", "response"],
    )

    cross_section = observed.loc[observed["time"].eq(2)].copy()
    cross_section["predictor"] = rng.normal(5, 1, len(cross_section))
    cross_section["response"] += 0.35 * cross_section["predictor"]
    fig, axes = plt.subplots(1, 3, sharex=True, sharey=True, figsize=(10, 3.4),
                             layout="constrained")
    for axis, (site, part) in zip(axes, cross_section.groupby("site")):
        fit = stats.linregress(part["predictor"], part["response"])
        sns.regplot(data=part, x="predictor", y="response", ci=95, seed=44,
                    scatter_kws={"s": 18, "alpha": 0.6}, ax=axis)
        axis.text(0.05, 0.93, f"n={len(part)} · slope={fit.slope:.2f}",
                  transform=axis.transAxes, va="top", fontsize=8)
        axis.set_title(f"Site {site}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"faceted_regression.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
