"""PyVista 结构网格与独立着色变量的 Python 绘图示例。"""

import argparse
from pathlib import Path


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    args = parser.parse_args()


    import numpy as np
    import pyvista as pv

    x = np.linspace(-3, 3, 51)

    y = np.linspace(-2, 2, 37)

    xx, yy = np.meshgrid(x, y)

    surface = np.exp(-0.45 * (xx**2 + yy**2)) + 0.2 * np.sin(2 * xx + yy)

    mesh = pv.StructuredGrid(xx, yy, surface)
    mesh.point_data["Signal"] = np.sin(xx).ravel(order="F")
    viewer = pv.Plotter(off_screen=True)
    viewer.add_mesh(mesh, scalars="Signal", cmap="viridis", show_edges=True)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "pyvista_structured_grid.png"
    viewer.show(screenshot=str(output), auto_close=True)
    print(output.resolve())


if __name__ == "__main__":
    main()
