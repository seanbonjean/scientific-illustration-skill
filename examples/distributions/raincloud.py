"""云雨图、横版与纵版的 Python 绘图示例。"""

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

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    fig, (horizontal, vertical) = plt.subplots(1, 2, figsize=(8, 4), layout="constrained")
    for baseline, data in enumerate(samples.values()):
        group_color = f"C{baseline}"
        grid = np.linspace(data.min(), data.max(), 170)
        density = stats.gaussian_kde(data)(grid)
        width = density / density.max() * 0.32
        rain = baseline - 0.20 + rng.uniform(-0.05, 0.05, len(data))
        horizontal.fill_between(grid, baseline, baseline + width, color=group_color, alpha=0.45)
        horizontal.scatter(data, rain, s=12, color=group_color, alpha=0.85)
        vertical.fill_betweenx(grid, baseline, baseline - width, color=group_color, alpha=0.45)
        vertical.scatter(2 * baseline - rain, data, s=12, color=group_color, alpha=0.85)
    horizontal.boxplot(list(samples.values()), positions=np.arange(len(samples)), widths=0.11,
                       orientation="horizontal", manage_ticks=False, showfliers=False)
    vertical.boxplot(list(samples.values()), positions=np.arange(len(samples)), widths=0.11,
                     manage_ticks=False, showfliers=False)
    horizontal.set(yticks=range(len(samples)), yticklabels=list(samples), xlabel="Value")
    vertical.set(xticks=range(len(samples)), xticklabels=list(samples), ylabel="Value")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"raincloud.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
