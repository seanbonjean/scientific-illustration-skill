"""向量箭矢、风羽与流线的 Python 绘图示例。"""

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

    x = np.linspace(-3, 3, 51)

    y = np.linspace(-2, 2, 37)

    xx, yy = np.meshgrid(x, y)

    grid_u, grid_v = -yy, xx

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), layout="constrained")
    subsampled = np.s_[::5, ::6]
    vectors = axes[0].quiver(xx[subsampled], yy[subsampled], grid_u[subsampled],
                             grid_v[subsampled], angles="xy", scale_units="xy", scale=7)
    axes[0].quiverkey(vectors, 0.82, 0.92, 2, "2 units")
    axes[1].barbs(xx[subsampled], yy[subsampled], 7 * grid_u[subsampled],
                  7 * grid_v[subsampled], length=5)
    axes[1].set_title("Wind barbs (knots)")
    speed = np.hypot(grid_u, grid_v)
    stream = axes[2].streamplot(x, y, grid_u, grid_v, color=speed, cmap="viridis", density=0.9)
    fig.colorbar(stream.lines, ax=axes[2], label="Speed")
    for axis in axes:
        axis.set_aspect("equal")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"quiver_barbs_and_streamlines.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
