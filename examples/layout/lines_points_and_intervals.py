"""折线加散点、误差与统计标签的 Python 绘图示例。"""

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

    rng = np.random.default_rng(44)

    time = np.arange(5)

    observed = pd.DataFrame(
        [(cohort, treatment, hour, unit, 1.5 + 0.55 * hour + 0.35 * cohort
          + 0.45 * (treatment == "Drug") + rng.normal(0, 0.40))
         for cohort in [1, 2, 3] for treatment in ["Placebo", "Drug"]
         for unit in range(10) for hour in time],
        columns=["site", "arm", "time", "unit", "response"],
    )

    site_one = observed.loc[observed["site"].eq(1)]
    fig, ax = plt.subplots(layout="constrained")
    for index, (name, subset) in enumerate(site_one.groupby("arm")):
        summary = subset.groupby("time")["response"].agg(["mean", "sem"])
        color = f"C{index}"
        ax.scatter(subset["time"], subset["response"], color=color, alpha=0.25, s=12)
        ax.errorbar(summary.index, summary["mean"], yerr=summary["sem"], fmt="o-",
                    capsize=3, color=color, label=name)
        ax.annotate(f'{summary["mean"].iloc[-1]:.2f}', (summary.index[-1], summary["mean"].iloc[-1]),
                    xytext=(7, 0), textcoords="offset points", color=color, va="center")
    ax.set(xlabel="Time", ylabel="Response (mean ± SE)", xlim=(-0.2, 4.6))
    ax.legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"lines_points_and_intervals.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
