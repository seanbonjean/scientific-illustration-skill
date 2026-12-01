"""三元散点、标注连线、三角梯度与密度图的 Python 绘图示例。"""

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
    from matplotlib.patches import Polygon
    from numpy.typing import NDArray
    from scipy import stats

    rng = np.random.default_rng(83)

    vertices = np.array([[0.5, np.sqrt(3) / 2], [0.0, 0.0], [1.0, 0.0]])

    def ternary_xy(components: NDArray) -> NDArray:
        """Map three nonnegative component columns in components into a 2D simplex."""
        data = np.asarray(components, dtype=float)
        if (data.ndim != 2 or data.shape[1] != 3 or not np.isfinite(data).all()
                or (data < 0).any() or (data.sum(axis=1) <= 0).any()):
            raise ValueError("Three finite nonnegative components with positive totals are required.")
        return data / data.sum(axis=1, keepdims=True) @ vertices

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), layout="constrained")
    for axis in axes:
        axis.add_patch(Polygon(vertices, fill=False, edgecolor="0.25", zorder=6))
        for dimension, vertex in enumerate(vertices):
            center = np.array([0.5, 0.28])
            label_position = center + (vertex - center) * 1.16
            axis.text(*label_position, ["A", "B", "C"][dimension], ha="center", va="center")
            for proportion in [0.25, 0.5, 0.75]:
                others = np.delete(vertices, dimension, axis=0)
                segment = proportion * vertex + (1 - proportion) * others
                axis.plot(*segment.T, color="0.75", lw=0.6, zorder=2)
                label_pos = proportion * vertex + (1 - proportion) * vertices[(dimension + 1) % 3]
                outward = label_pos - center
                label_pos += 0.043 * outward / np.linalg.norm(outward)
                axis.text(*label_pos, f"{proportion:.0%}", fontsize=6, ha="center", va="center")
        axis.set(xlim=(-0.12, 1.12), ylim=(-0.10, 1.00), aspect="equal")
        axis.set_axis_off()

    mixtures = rng.dirichlet([2, 3, 4], size=155)
    positions = ternary_xy(mixtures)
    axes[0].scatter(*positions.T, c=np.where(mixtures[:, 0] > 0.35, "#0072B2", "#E69F00"),
                    s=17, alpha=0.7)
    axes[0].plot(*positions[[0, 3, 7]].T, "-o", color="0.2", lw=0.8)
    axes[0].annotate("Sample 8", positions[7], xytext=(6, 12),
                     textcoords="offset points", arrowprops={"arrowstyle": "->"}, fontsize=8)
    step_count = 18
    lattice = np.array([(a, b, step_count - a - b)
                        for a in range(step_count + 1) for b in range(step_count + 1 - a)]) / step_count
    xy_grid = ternary_xy(lattice)
    # A synthetic fourth variable on the valid composition domain.
    # 在有效三元组成空间内定义演示用的第四变量。
    response = lattice[:, 0] ** 2 + 0.7 * lattice[:, 1]
    field = axes[1].tripcolor(*xy_grid.T, response, shading="gouraud", cmap="viridis")
    axes[1].tricontour(*xy_grid.T, response, levels=5, colors="white", linewidths=0.6)
    fig.colorbar(field, ax=axes[1], label="Response")
    kde = stats.gaussian_kde(positions.T)(positions.T)
    order = np.argsort(kde)
    dots = axes[2].scatter(*positions[order].T, c=kde[order], s=16)
    fig.colorbar(dots, ax=axes[2], label="Estimated density")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"ternary_plots.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
