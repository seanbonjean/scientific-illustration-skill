"""3D 热图与三维频数热图的 Python 绘图示例。"""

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
    import matplotlib as mpl
    import matplotlib.pyplot as plt

    rng = np.random.default_rng(26)

    signals = rng.normal(loc=[0, 0.3, 0.7, 0.5], size=(70, 4))
    edges = np.linspace(-4, 4, 9)
    counts = np.column_stack([np.histogram(column, bins=edges)[0] for column in signals.T])
    row, column = np.indices(counts.shape)
    norm = mpl.colors.Normalize(0, counts.max())
    cmap = mpl.colormaps["Greens"]
    fig = plt.figure(figsize=(7, 5), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    nonzero = counts.ravel() > 0
    ax.bar3d(column.ravel()[nonzero], row.ravel()[nonzero], 0, 0.78, 0.78,
             counts.ravel()[nonzero], color=cmap(norm(counts.ravel()[nonzero])), shade=False)
    ax.set(xlabel="Sample", ylabel="Value bin", zlabel="Count")
    ax.set_xticks(np.arange(signals.shape[1]) + 0.39, ["S1", "S2", "S3", "S4"])
    ax.set_yticks(np.arange(len(edges) - 1) + 0.39,
                  [f"{left:.0f} to {right:.0f}" for left, right in zip(edges, edges[1:])])
    fig.colorbar(mpl.cm.ScalarMappable(norm=norm, cmap=cmap), ax=ax, label="Count", shrink=0.65)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"frequency_heatmap_3d.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
