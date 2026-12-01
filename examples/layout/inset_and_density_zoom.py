"""插图、局部放大和嵌入密度小图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(44)

    grid = np.linspace(-3, 4, 240)
    values = rng.normal(0, 1, 100)
    subset = rng.normal(1, 0.55, 45)
    density = stats.gaussian_kde(values)
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    ax.plot(grid, density(grid), label=f"Full sample, n={len(values)}")
    ax.set(xlabel="Observation", ylabel="Density", ylim=(0, 0.49))
    ax.legend(loc="upper left")
    zoom = ax.inset_axes([0.66, 0.11, 0.29, 0.27])
    zoom.plot(grid, density(grid))
    zoom.set(xlim=(1.6, 2.6), ylim=(0, 0.14), xticks=[1.6, 2.6])
    ax.indicate_inset_zoom(zoom, edgecolor="0.35")
    inset = ax.inset_axes([0.66, 0.60, 0.29, 0.31])
    inset.plot(grid, stats.gaussian_kde(subset)(grid), color="tab:orange")
    inset.set(xlim=(-1, 3), title=f"Subset, n={len(subset)}", xticks=[0, 2])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"inset_and_density_zoom.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
