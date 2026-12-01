"""三维线框、结构曲面和三角曲面的 Python 绘图示例。"""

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

    fig = plt.figure(figsize=(11, 4), layout="constrained")
    wire = fig.add_subplot(131, projection="3d")
    structured = fig.add_subplot(132, projection="3d")
    triangular = fig.add_subplot(133, projection="3d")
    wire.plot_wireframe(xx, yy, surface, rstride=4, cstride=4, linewidth=0.6)
    layer = structured.plot_surface(xx, yy, surface, cmap="viridis", linewidth=0)
    fig.colorbar(layer, ax=structured, shrink=0.56, label="Z value")
    flat_x, flat_y, flat_z = xx[::4, ::4].ravel(), yy[::4, ::4].ravel(), surface[::4, ::4].ravel()
    triangular.plot_trisurf(flat_x, flat_y, flat_z, cmap="viridis", edgecolor="0.35", linewidth=0.25)
    for axis in (wire, structured, triangular):
        axis.view_init(elev=28, azim=-60)
        axis.set(xlabel="X", ylabel="Y", zlabel="Z")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"wireframe_and_surfaces.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
