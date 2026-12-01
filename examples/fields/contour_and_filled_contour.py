"""等值线与填色等值线的 Python 绘图示例。"""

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

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
    levels = [-0.1, 0, 0.2, 0.4, 0.6, 0.8, 1.0]
    lines = axes[0].contour(xx, yy, surface, levels=levels)
    axes[0].clabel(lines, inline=True, fontsize=8)
    field = axes[1].contourf(xx, yy, surface, levels=levels, cmap="viridis", extend="both")
    fig.colorbar(field, ax=axes[1], label="Scalar field")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"contour_and_filled_contour.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
