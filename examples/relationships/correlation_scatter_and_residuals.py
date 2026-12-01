"""相关性散点、拟合线、分组统计与残差图的 Python 绘图示例。"""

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
    from scipy import stats

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
    for color_index, (name, subset) in enumerate(points.groupby("group")):
        result = stats.linregress(subset["x"], subset["y"])
        x_grid = np.linspace(subset["x"].min(), subset["x"].max(), 100)
        color = f"C{color_index}"
        axes[0].scatter(subset["x"], subset["y"], s=13, alpha=0.45, color=color)
        axes[0].plot(x_grid, result.intercept + result.slope * x_grid, color=color,
                     label=f"{name}, n={len(subset)}, r={result.rvalue:.2f}, p={result.pvalue:.2g}")
        fitted = result.intercept + result.slope * subset["x"]
        axes[1].scatter(fitted, subset["y"] - fitted, s=15, color=color, alpha=0.55)
    axes[0].set(xlabel="X", ylabel="Y")
    axes[0].legend(fontsize=7)
    axes[1].axhline(0, color="0.4", linestyle="--")
    axes[1].set(xlabel="Fitted value", ylabel="Residual")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"correlation_scatter_and_residuals.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
