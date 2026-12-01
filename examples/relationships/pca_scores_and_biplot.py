"""PCA 二维、三维得分和双标图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    features = points[["x", "y", "weight"]].assign(extra=0.65 * y + rng.normal(size=len(x)))

    values = features.to_numpy()
    standardized = (values - values.mean(axis=0)) / values.std(axis=0, ddof=1)
    sample_vectors, singular_values, feature_vectors = np.linalg.svd(standardized, full_matrices=False)
    scores = sample_vectors * singular_values
    explained = 100 * singular_values**2 / np.sum(singular_values**2)
    axis_labels = [f"PC{i + 1} ({part:.1f}%)" for i, part in enumerate(explained)]
    fig, (flat, biplot) = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    spatial_figure = plt.figure(figsize=(5.2, 4.3), layout="constrained")
    spatial = spatial_figure.add_subplot(111, projection="3d")
    for name in np.unique(group):
        mask = group == name
        flat.scatter(*scores[mask, :2].T, s=14, label=name, alpha=0.65)
        spatial.scatter(*scores[mask, :3].T, s=14, label=name, alpha=0.65)
    flat.set(xlabel=axis_labels[0], ylabel=axis_labels[1])
    flat.legend()
    spatial.set(xlabel=axis_labels[0], ylabel=axis_labels[1], zlabel=axis_labels[2])
    root_values = np.sqrt(singular_values[:2])
    biplot.scatter(*(sample_vectors[:, :2] * root_values).T, s=10, alpha=0.4)
    loadings = feature_vectors[:2].T * root_values
    biplot.update_datalim(np.vstack([[0, 0], loadings]))
    for index, (name, (dx, dy)) in enumerate(zip(features, loadings)):
        ink = f"C{index + 2}"
        side = -1 if dx < 0 else 1
        biplot.annotate("", xy=(dx, dy), xytext=(0, 0),
                        arrowprops={"arrowstyle": "->", "color": ink, "lw": 1.1})
        biplot.annotate(name, xy=(dx, dy), xytext=(3 * side, 7 + 13 * (index % 3)),
                        textcoords="offset points", ha="right" if dx < 0 else "left", color=ink,
                        arrowprops={"arrowstyle": "-", "color": ink, "lw": 0.6}, fontsize=8)
    biplot.set(xlabel=axis_labels[0], ylabel=axis_labels[1], title="Symmetric biplot")
    biplot.margins(x=0.14, y=0.18)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        for stem, figure in (
            ("pca_scores_and_biplot", fig),
            ("pca_scores_3d", spatial_figure),
        ):
            output = args.output_dir / f"{stem}.{args.format}"
            figure.savefig(output, dpi=170, facecolor="white")
            plt.close(figure)
            print(output.resolve())


if __name__ == "__main__":
    main()
