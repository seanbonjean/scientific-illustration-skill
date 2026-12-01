"""Cartopy 七种投影对照的 Python 绘图示例。"""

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

    import matplotlib.pyplot as plt
    import cartopy.crs as ccrs

    source_crs = ccrs.PlateCarree()
    projections = {
        "Plate Carree": ccrs.PlateCarree(),
        "Equal Earth": ccrs.EqualEarth(),
        "Orthographic": ccrs.Orthographic(central_longitude=90, central_latitude=45),
        "Albers": ccrs.AlbersEqualArea(central_longitude=105, central_latitude=35,
                                      standard_parallels=(25, 47)),
        "Interrupted Goode": ccrs.InterruptedGoodeHomolosine(emphasis="land"),
        "Sinusoidal": ccrs.Sinusoidal(),
        "Lambert conformal": ccrs.LambertConformal(central_longitude=105, central_latitude=40,
                                                  standard_parallels=(25, 47)),
    }
    fig = plt.figure(figsize=(11, 6), layout="constrained")
    for position, (name, projection) in enumerate(projections.items(), 1):
        axis = fig.add_subplot(2, 4, position, projection=projection)
        if name in {"Lambert conformal", "Albers"}:
            axis.set_extent([72, 136, 17, 54], crs=source_crs)
        else:
            axis.set_global()
        axis.gridlines(alpha=0.3)
        axis.scatter([100, 112, 120], [31, 40, 48], transform=source_crs, s=13)
        axis.set_title(name)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"cartopy_projections.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
