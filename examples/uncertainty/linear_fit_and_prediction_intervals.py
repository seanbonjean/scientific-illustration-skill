"""线性拟合、均值置信区间与新观测预测区间的 Python 绘图示例。"""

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
    from scipy import stats

    rng = np.random.default_rng(39)

    x = np.linspace(0, 8, 40)

    y = 1.5 + 0.4 * x + rng.normal(0, 0.55, x.size)

    grid = np.linspace(x.min(), x.max(), 180)

    fit = stats.linregress(x, y)
    n = len(x)
    fitted = fit.intercept + fit.slope * grid
    residual_scale = np.sqrt(np.sum((y - fit.intercept - fit.slope * x)**2) / (n - 2))
    leverage = 1 / n + (grid - x.mean())**2 / np.sum((x - x.mean())**2)
    critical = stats.t.ppf(0.975, df=n - 2)
    mean_width = critical * residual_scale * np.sqrt(leverage)
    prediction_width = critical * residual_scale * np.sqrt(1 + leverage)
    fig, ax = plt.subplots(layout="constrained")
    ax.scatter(x, y, s=14, label="Observation")
    ax.fill_between(grid, fitted - prediction_width, fitted + prediction_width, color="C0",
                    alpha=0.13, label="95% pointwise prediction interval")
    ax.fill_between(grid, fitted - mean_width, fitted + mean_width, color="C0",
                    alpha=0.38, label="95% pointwise mean CI")
    ax.plot(grid, fitted, color="C0")
    ax.legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"linear_fit_and_prediction_intervals.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
