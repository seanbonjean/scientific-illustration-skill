"""连续渐变填色山峦图的 Python 绘图示例。"""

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
    import matplotlib as mpl
    from matplotlib.collections import PolyCollection

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    frame = pd.DataFrame([(group, value) for group, data in samples.items() for value in data],
                         columns=["group", "value"])

    all_values = frame["value"].to_numpy()

    fig, ax = plt.subplots(figsize=(6.4, 3.7), layout="constrained")
    grid = np.linspace(all_values.min() - 1.5, all_values.max() + 1.5, 220)
    norm = mpl.colors.Normalize(grid.min(), grid.max())
    for level, data in enumerate(samples.values()):
        height = level + 3 * stats.gaussian_kde(data)(grid)
        strips = [[(left, level), (right, level), (right, right_peak), (left, left_peak)]
                  for left, right, left_peak, right_peak in zip(grid[:-1], grid[1:], height[:-1], height[1:])]
        layer = PolyCollection(strips, edgecolors="face", linewidths=0.25, cmap="viridis", norm=norm)
        layer.set_array((grid[1:] + grid[:-1]) / 2)
        ax.add_collection(layer)
        ax.plot(grid, height, color="0.2", linewidth=0.85)
    ax.set(yticks=range(len(samples)), yticklabels=list(samples), xlabel="Value")
    fig.colorbar(layer, ax=ax, label="Value")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"gradient_ridgeline.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
