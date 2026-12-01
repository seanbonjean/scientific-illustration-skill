"""置信带、嵌套置信带与拟合抽样线的 Python 绘图示例。"""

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

    x = np.linspace(0, 8, 40)

    y = 1.5 + 0.4 * x + rng.normal(0, 0.55, x.size)

    grid = np.linspace(x.min(), x.max(), 180)

    fit_draws = []
    for _ in range(240):
        rows = rng.integers(0, len(x), len(x))
        slope, intercept = np.polyfit(x[rows], y[rows], deg=1)
        fit_draws.append(intercept + slope * grid)
    fit_draws = np.asarray(fit_draws)
    baseline_fit = np.polyval(np.polyfit(x, y, deg=1), grid)
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
    for level, alpha in [(0.95, 0.2), (0.50, 0.45)]:
        tail = (1 - level) / 2
        band = np.quantile(fit_draws, [tail, 1 - tail], axis=0)
        axes[0].fill_between(grid, *band, color="tab:blue", alpha=alpha,
                             label=f"{level:.0%} pointwise bootstrap")
    axes[0].scatter(x, y, s=11, color="0.45")
    axes[0].plot(grid, baseline_fit, color="tab:blue")
    axes[0].legend()
    axes[1].plot(grid, fit_draws[::8].T, color="tab:blue", alpha=0.14)
    axes[1].plot(grid, baseline_fit, color="black", linewidth=1.4)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"graded_bands_and_fitted_draws.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
