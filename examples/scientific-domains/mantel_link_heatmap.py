"""Mantel 检验连线与上、下三角热图的 Python 绘图示例。"""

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
    import pandas as pd
    import matplotlib.pyplot as plt
    from numpy.typing import NDArray
    from scipy import stats
    from scipy.spatial.distance import pdist, squareform
    from matplotlib.patches import FancyArrowPatch
    from matplotlib.lines import Line2D
    import seaborn as sns

    rng = np.random.default_rng(83)

    def mantel_pearson(left: NDArray, right: NDArray, permutations: int,
                       random: np.random.Generator) -> tuple[float, float]:
        """Correlate same-order distance matrices left and right using full label permutations.

        permutations gives the number of unrestricted shuffles. random controls reproducibility.
        """
        if (left.ndim != 2 or left.shape[0] != left.shape[1] or left.shape != right.shape
                or len(left) < 4 or permutations < 1):
            raise ValueError("Use matching square distance matrices and positive permutations.")
        flat = np.triu_indices(len(left), k=1)
        for matrix in [left, right]:
            if (not np.isfinite(matrix).all() or not np.allclose(matrix, matrix.T)
                    or not np.allclose(np.diag(matrix), 0) or (matrix < 0).any()
                    or np.std(matrix[flat]) <= 0):
                raise ValueError("Distances must be finite, nonconstant, symmetric, and zero on the diagonal.")
        right_centered = right[flat] - right[flat].mean()
        left_mean = left[flat].mean()
        scale = np.linalg.norm(left[flat] - left_mean) * np.linalg.norm(right_centered)
        observed = (left[flat] - left_mean) @ right_centered / scale
        extreme = 0
        for _ in range(permutations):
            order = random.permutation(len(left))
            permuted = left[order[flat[0]], order[flat[1]]] - left_mean
            extreme += int(abs(permuted @ right_centered / scale) >= abs(observed) - 1e-12)
        return float(observed), (extreme + 1) / (permutations + 1)

    levels = ["Env A", "Env B", "Env C", "Env D"]
    environment = pd.DataFrame(rng.normal(size=(26, 4)), columns=levels)
    groups = [rng.normal(size=(26, 3)), rng.normal(size=(26, 2))]
    groups[0][:, 0] += 1.4 * environment["Env A"].to_numpy()
    groups[1][:, 1] += 1.3 * environment["Env C"].to_numpy()
    results = [mantel_pearson(squareform(pdist(group_data)), squareform(pdist(environment[[name]])),
                             499, rng) for group_data in groups for name in levels]
    corrected = stats.false_discovery_control([p for _, p in results])
    corr = environment.corr()
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    for axis, triangle in zip(axes, ["lower", "upper"]):
        blocked = (np.triu if triangle == "lower" else np.tril)(np.ones(corr.shape, bool))
        image = sns.heatmap(corr, cmap="RdBu_r", mask=blocked, vmin=-1, vmax=1, cbar=False,
                             square=True, linewidths=0.35, ax=axis)
        anchor_x = -1.3 if triangle == "upper" else 5.3
        for group_index, group_label in enumerate(["Set 1", "Set 2"]):
            start = (anchor_x, 1.15 + 1.5 * group_index)
            axis.scatter(*start, s=19, color="0.2", zorder=3)
            axis.text(start[0], start[1] - 0.14, group_label, ha="center", va="bottom", fontsize=8)
            for column in range(len(levels)):
                number = group_index * len(levels) + column
                effect, _ = results[number]
                arc = FancyArrowPatch(start, (column + 0.5, column + 0.5),
                                      connectionstyle="arc3,rad=0.15", arrowstyle="-",
                                      lw=0.6 + 3 * abs(effect), ls="-" if effect >= 0 else "--",
                                      color="#0072B2" if corrected[number] < 0.05 else "#AAAAAA")
                axis.add_patch(arc)
        axis.set_xlim(-1.7 if triangle == "upper" else 0, 4 if triangle == "upper" else 5.7)
        axis.set_title(f"{triangle.title()} triangle")
    fig.colorbar(image.collections[0], ax=axes, label="Environmental Pearson r", shrink=0.63)
    fig.legend(handles=[Line2D([], [], color="#0072B2", label="BH-adjusted p < 0.05"),
                        Line2D([], [], color="#AAAAAA", label="BH-adjusted p ≥ 0.05")],
               loc="outside lower center", ncols=2)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"mantel_link_heatmap.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
