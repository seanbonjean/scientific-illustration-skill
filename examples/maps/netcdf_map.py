"""NetCDF 经纬格网的时间切片和地图投影的 Python 绘图示例。"""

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
    from matplotlib.axes import Axes
    import xarray as xr
    import cartopy.crs as ccrs
    from tempfile import TemporaryDirectory

    def netcdf_map(path: str, variable: str, time_index: int) -> Axes:
        """Plot a lon/lat grid. path is a CF-style file, variable selects the field, time_index selects a slice."""
        with xr.open_dataset(path) as dataset:
            grid = dataset[variable].isel(time=time_index).transpose("lat", "lon").load()
        fig, axis = plt.subplots(subplot_kw={"projection": ccrs.EqualEarth()}, layout="constrained")
        layer = axis.pcolormesh(grid["lon"], grid["lat"], grid,
                                transform=ccrs.PlateCarree(), shading="auto")
        fig.colorbar(layer, ax=axis, label=grid.attrs.get("units", variable))
        return axis

    latitudes = np.linspace(-80, 80, 64)
    longitudes = np.linspace(-177.5, 177.5, 72)
    field = np.outer(np.cos(np.deg2rad(latitudes)), np.sin(np.deg2rad(longitudes)))
    dataset = xr.Dataset(
        {"anomaly": (("time", "lat", "lon"), np.array([field, field * 0.7]), {"units": "K"})},
        coords={"time": [0, 1], "lat": latitudes, "lon": longitudes},
    )
    with TemporaryDirectory() as temporary:
        path = Path(temporary) / "demo_grid.nc"
        dataset.to_netcdf(path, engine="scipy")
        map_ax = netcdf_map(str(path), "anomaly", 0)
    map_ax.set_global()
    map_ax.gridlines(alpha=0.25)
    map_ax.set_title("Synthetic anomaly · time 0")
    fig = map_ax.figure

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"netcdf_map.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
