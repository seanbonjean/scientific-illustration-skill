"""LOWESS 平滑与分位数回归线的 Python 绘图示例。"""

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
    import statsmodels.api as sm

    rng = np.random.default_rng(39)

    x = np.linspace(0, 8, 40)

    y = 1.5 + 0.4 * x + rng.normal(0, 0.55, x.size)

    grid = np.linspace(x.min(), x.max(), 180)

    nonlinear = np.sin(x / 2) + rng.normal(0, 0.16 + x / 35, x.size)
    fit = sm.nonparametric.lowess(nonlinear, x, frac=0.4, it=0, xvals=grid)
    resampled_curves = []
    for _ in range(120):
        rows = rng.choice(len(x), len(x), replace=True)
        resampled_curves.append(sm.nonparametric.lowess(
            nonlinear[rows], x[rows], frac=0.4, it=0, xvals=grid))
    bounds = np.quantile(resampled_curves, [0.025, 0.975], axis=0)
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), layout="constrained")
    axes[0].scatter(x, nonlinear, s=13)
    axes[0].plot(grid, fit)
    axes[0].fill_between(grid, *bounds, alpha=0.3, label="95% pointwise bootstrap")
    axes[0].legend()
    axes[1].scatter(x, y, s=13, alpha=0.45)
    for quantile in [0.1, 0.5, 0.9]:
        model = sm.QuantReg(y, sm.add_constant(x)).fit(q=quantile)
        axes[1].plot(grid, model.predict(sm.add_constant(grid)), label=f"q={quantile}")
    axes[1].legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"lowess_and_quantile_regression.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
