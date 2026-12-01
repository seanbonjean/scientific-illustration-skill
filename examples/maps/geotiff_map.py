"""GeoTIFF 读图、掩膜和区域裁切的 Python 绘图示例。"""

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
    import rasterio
    from rasterio.mask import mask
    from rasterio.io import MemoryFile
    from rasterio.transform import from_origin

    def geotiff_axes(path: str | Path, region_shapes: list[dict] | None = None) -> Axes:
        """Draw the first band of path. region_shapes are optional GeoJSON geometries in the raster CRS."""
        with rasterio.open(path) as dataset:
            if (not dataset.crs or not np.isclose(dataset.transform.b, 0)
                    or not np.isclose(dataset.transform.d, 0)
                    or dataset.transform.a == 0 or dataset.transform.e == 0):
                raise ValueError("Use a raster with a known CRS and an axis-aligned grid.")
            if region_shapes is None:
                data = dataset.read(1, masked=True)
                transform = dataset.transform
            else:
                bands, transform = mask(dataset, region_shapes, indexes=[1], crop=True, filled=False)
                data = bands[0]
            height, width = data.shape
            first_x, first_y = transform * (0, 0)
            last_x, last_y = transform * (width, height)
            extent = (min(first_x, last_x), max(first_x, last_x),
                      min(first_y, last_y), max(first_y, last_y))
            if transform.a < 0:
                data = data[:, ::-1]
        fig, axis = plt.subplots(layout="constrained")
        value = axis.imshow(data, origin="upper" if transform.e < 0 else "lower",
                           extent=extent, interpolation="nearest")
        fig.colorbar(value, ax=axis, label="Raster value")
        return axis

    rows, columns = np.mgrid[:48, :64]
    raster_values = (np.sin(columns / 9) + np.cos(rows / 10)).astype("float32")
    raster_values[rows < 8] = -9999
    region = {"type": "Polygon",
              "coordinates": [[(1100, 2850), (2450, 3100), (2350, 3900),
                               (1100, 3860), (1100, 2850)]]}
    with MemoryFile() as sample:
        with sample.open(driver="GTiff", height=48, width=64, count=1, dtype="float32",
                         crs="EPSG:3857", transform=from_origin(1000, 4000, 25, 25),
                         nodata=-9999) as dataset:
            dataset.write(raster_values, 1)
        raster_ax = geotiff_axes(sample.name, [region])
    fig = raster_ax.figure
    raster_ax.set(xlabel="Easting (m)", ylabel="Northing (m)", title="Clipped synthetic GeoTIFF")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"geotiff_map.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
