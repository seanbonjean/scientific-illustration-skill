"""图像栅格、规则热图和不等距网格着色的 Python 绘图示例。"""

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

    x = np.linspace(-3, 3, 51)

    y = np.linspace(-2, 2, 37)

    xx, yy = np.meshgrid(x, y)

    surface = np.exp(-0.45 * (xx**2 + yy**2)) + 0.2 * np.sin(2 * xx + yy)

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), layout="constrained")
    mask = np.ma.masked_where((xx > 1.6) & (yy > 0.8), surface)
    cmap = mpl.colormaps["viridis"].with_extremes(bad="#DDDDDD")
    spacing_x, spacing_y = x[1] - x[0], y[1] - y[0]
    image = axes[0].imshow(mask, origin="lower", interpolation="nearest", cmap=cmap,
                           extent=(x[0] - spacing_x / 2, x[-1] + spacing_x / 2,
                                   y[0] - spacing_y / 2, y[-1] + spacing_y / 2))
    x_edges = np.array([-3, -1.8, -0.4, 0.2, 1.2, 3])
    y_edges = np.array([-2, -1.7, -0.3, 1.2, 2])
    x_centers = (x_edges[:-1] + x_edges[1:]) / 2
    y_centers = (y_edges[:-1] + y_edges[1:]) / 2
    cell_values = np.sin(x_centers)[None, :] + np.cos(y_centers)[:, None]
    mesh = axes[1].pcolormesh(x_edges, y_edges, cell_values, shading="flat", cmap=cmap)
    fig.colorbar(image, ax=axes[0], label="Measured signal")
    fig.colorbar(mesh, ax=axes[1], label="Cell value")
    for axis in axes:
        axis.set_aspect("equal")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"raster_and_gridded_field.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
