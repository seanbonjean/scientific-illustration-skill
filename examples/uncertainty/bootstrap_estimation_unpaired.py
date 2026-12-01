"""两独立样本的均值差与自助分布的 Python 绘图示例。"""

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

    control = rng.normal(2.2, 0.65, 25)
    treatment = rng.normal(2.8, 0.65, 29)
    bootstrap_control = rng.choice(control, size=(3000, len(control)), replace=True).mean(axis=1)
    bootstrap_treatment = rng.choice(treatment, size=(3000, len(treatment)), replace=True).mean(axis=1)
    boot_differences = bootstrap_treatment - bootstrap_control
    estimate = treatment.mean() - control.mean()
    low, high = np.quantile(boot_differences, [0.025, 0.975])
    fig, (raw, effects) = plt.subplots(1, 2, figsize=(7.4, 3.8), layout="constrained")
    for index, values in enumerate([control, treatment]):
        raw.scatter(index + rng.uniform(-0.075, 0.075, len(values)), values, s=18, alpha=0.65)
        raw.hlines(values.mean(), index - 0.15, index + 0.15, color="0.25", lw=2)
    raw.set(xticks=[0, 1], xticklabels=["Control", "Treatment"], ylabel="Response")
    effects.hist(boot_differences, bins=24, density=True, color="#c7e2ef", edgecolor="white")
    effects.axvline(0, color="0.5", ls="--")
    effects.hlines(0, low, high, lw=2.5, color="0.15")
    effects.scatter(estimate, 0, color="0.15", zorder=3)
    effects.set(xlabel="Mean difference (Treatment − Control)", ylabel="Bootstrap density")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bootstrap_estimation_unpaired.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
