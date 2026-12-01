"""三维 DEM 地形与底面等高线的 Python 绘图示例。"""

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

    surface = np.exp(-0.45 * (xx**2 + yy**2)) + 0.2 * np.sin(2 * xx + yy)

    elevation = 500 + 540 * surface
    fig = plt.figure(figsize=(7, 5), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    terrain = ax.plot_surface(xx, yy, elevation, cmap="terrain", alpha=0.94)
    ax.contour(xx, yy, elevation, zdir="z", offset=260, levels=8, cmap="terrain",
               vmin=elevation.min(), vmax=elevation.max())
    ax.set(xlabel="Easting (km)", ylabel="Northing (km)", zlabel="Elevation (m)", zlim=(260, 1160))
    ax.view_init(elev=32, azim=-58)
    fig.colorbar(terrain, ax=ax, label="Elevation (m)", shrink=0.65)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"dem_surface_and_contours.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
