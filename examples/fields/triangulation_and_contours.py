"""不规则三角网、三角着色和三角等值线的 Python 绘图示例。"""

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
    import matplotlib.tri as mtri

    rng = np.random.default_rng(26)

    sample_x = rng.uniform(-2, 2, 100)
    sample_y = rng.uniform(-1.5, 1.5, 100)
    sample_z = np.cos(sample_x) + 0.35 * sample_y
    triangles = mtri.Triangulation(sample_x, sample_y)
    too_flat = mtri.TriAnalyzer(triangles).get_flat_tri_mask(min_circle_ratio=0.02)
    triangles.set_mask(too_flat)
    fig, axes = plt.subplots(2, 2, figsize=(8, 6), layout="constrained")
    axes[0, 0].triplot(triangles, lw=0.45)
    color = axes[0, 1].tripcolor(triangles, sample_z, shading="flat", cmap="viridis")
    fig.colorbar(color, ax=axes[0, 1], label="Value")
    axes[1, 0].tricontour(triangles, sample_z, levels=9)
    axes[1, 1].tricontourf(triangles, sample_z, levels=9)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"triangulation_and_contours.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
