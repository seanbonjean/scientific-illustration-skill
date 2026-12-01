"""标准与分面火山图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(83)

    targets = pd.DataFrame({
        "feature": [f"F{index + 1}" for index in range(120)],
        "effect": rng.normal(0, 1.3, 120),
        "q": 10**(-rng.uniform(0.05, 5.2, 120)),
        "contrast": np.repeat(["Contrast A", "Contrast B", "Contrast C"], 40),
    })
    targets["log_q"] = -np.log10(targets["q"])
    cutoff, q_limit = 1.0, 0.05
    fig, axes = plt.subplots(1, 3, sharex=True, sharey=True, figsize=(10, 3.5), layout="constrained")
    for axis, (name, part) in zip(axes, targets.groupby("contrast")):
        significant = part["q"].lt(q_limit) & part["effect"].abs().ge(cutoff)
        colors = np.where(significant, np.where(part["effect"] > 0, "#D55E00", "#0072B2"), "0.65")
        axis.scatter(part["effect"], part["log_q"], c=colors, s=17)
        axis.axvline(-cutoff, color="0.45", ls="--", lw=0.8)
        axis.axvline(cutoff, color="0.45", ls="--", lw=0.8)
        axis.axhline(-np.log10(q_limit), color="0.45", ls="--", lw=0.8)
        for row in part.loc[significant].nlargest(2, "log_q").itertuples():
            axis.annotate(row.feature, (row.effect, row.log_q), xytext=(2, 4),
                          textcoords="offset points", fontsize=7)
        axis.set(title=name, xlabel="Effect")
    axes[0].set_ylabel("−log10(adjusted p)")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"volcano_facets.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
