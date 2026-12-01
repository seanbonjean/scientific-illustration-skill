"""PyGMT 透视地形与面上等高线的 Python 绘图示例。"""

import argparse
from pathlib import Path


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    parser.add_argument("--format", choices=('png', 'pdf'), default="png")
    args = parser.parse_args()


    import numpy as np
    import pygmt
    import xarray as xr

    x = np.linspace(-3, 3, 51)

    y = np.linspace(-2, 2, 37)

    xx, yy = np.meshgrid(x, y)

    surface = np.exp(-0.45 * (xx**2 + yy**2)) + 0.2 * np.sin(2 * xx + yy)

    lon = 100 + x / 8
    lat = 32 + y / 8
    elevation = 500 + 540 * surface
    elevation_grid = xr.DataArray(elevation, coords={"lat": lat, "lon": lon},
                                  dims=("lat", "lon"), name="elevation", attrs={"units": "m"})
    terrain_fig = pygmt.Figure()
    pygmt.makecpt(cmap="geo", series=[0, 1200, 100])
    terrain_fig.grdview(grid=elevation_grid, projection="M11c", perspective=[140, 30],
                        frame=["xaf", "yaf", "zaf+lElevation (m)", "WSneZ"], zsize="2c",
                        surftype="surface", cmap=True, contour_pen="0.25p,gray35",
                        shading="+a45+nt0.6")
    terrain_fig.colorbar(frame="af+lElevation (m)")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / f"pygmt_terrain.{args.format}"
    terrain_fig.savefig(str(output))
    print(output.resolve())


if __name__ == "__main__":
    main()
