"""密度着色散点、二维密度等值线与填色的 Python 绘图示例。"""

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
    import seaborn as sns
    from scipy import stats

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    fig, axes = plt.subplots(1, 3, figsize=(11, 3), layout="constrained")
    coordinates = np.vstack([x, y])
    density = stats.gaussian_kde(coordinates)(coordinates)
    order = np.argsort(density)
    dots = axes[0].scatter(x[order], y[order], c=density[order], s=16)
    fig.colorbar(dots, ax=axes[0], label="Estimated joint density")
    sns.kdeplot(x=x, y=y, levels=[0.1, 0.3, 0.5, 0.7, 0.9], ax=axes[1])
    sns.kdeplot(x=x, y=y, levels=8, fill=True, cbar=True, ax=axes[2])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"density_scatter_and_contours.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
