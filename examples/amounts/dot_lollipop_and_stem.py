"""类别点图、棒棒糖图与茎图的 Python 绘图示例。"""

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

    categories = ["Control", "Treatment A", "Treatment B"]

    values = np.array([7, 13, 10])

    positions = np.arange(len(categories))

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.2), layout="constrained")
    axes[0].scatter(values, positions)
    axes[1].hlines(positions, 0, values, color="0.5")
    axes[1].scatter(values, positions, color="tab:orange")
    axes[2].stem(positions, values, basefmt="0.5")
    for axis in axes[:2]:
        axis.set_yticks(positions, categories)
    axes[2].set_xticks(positions, categories, rotation=20)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"dot_lollipop_and_stem.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
