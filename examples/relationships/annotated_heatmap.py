"""热力图、数值标注与瓦片图的 Python 绘图示例。"""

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
    from matplotlib.patches import Rectangle

    rng = np.random.default_rng(23)

    matrix = pd.DataFrame(rng.normal(size=(9, 6)),
                          index=[f"S{i}" for i in range(9)], columns=[f"F{i}" for i in range(6)])

    cube = matrix.iloc[:5, :5].copy()
    cube.iloc[1, 0] = np.nan
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
    sns.heatmap(cube, cmap="coolwarm", center=0, mask=cube.isna(),
                cbar_kws={"label": "Value"}, ax=axes[0])
    sns.heatmap(cube, annot=True, fmt=".1f", linewidths=0.5, cmap="coolwarm",
                center=0, cbar=False, ax=axes[1])
    axes[1].add_patch(Rectangle((2, 1), 2, 2, fill=False, ec="black", lw=1.5))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"annotated_heatmap.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
