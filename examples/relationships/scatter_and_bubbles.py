"""散点图、分组散点图和气泡图的 Python 绘图示例。"""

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
    import seaborn as sns

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
    sns.scatterplot(data=points, x="x", y="y", hue="group", style="group", ax=axes[0])
    axes[1].scatter(x, y, s=12 * z, alpha=0.4)
    for reference in [2, 6, 12]:
        axes[1].scatter([], [], s=12 * reference, alpha=0.4, color="C0", label=str(reference))
    axes[1].legend(title="Weight")
    axes[1].set(xlabel="X value", ylabel="Y value")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"scatter_and_bubbles.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
