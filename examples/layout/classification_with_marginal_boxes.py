"""分类区域散点与对齐的边缘箱线的 Python 绘图示例。"""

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

    rng = np.random.default_rng(44)

    x = rng.uniform(0, 6, 60)
    y = rng.uniform(0, 4, 60)
    classification = x >= 2.3 + 0.35 * y
    fig, (top, bottom) = plt.subplots(2, 1, sharex=True, height_ratios=[1, 3],
                                      figsize=(6, 4.2), layout="constrained")
    area = [(2.3, 0), (6, 0), (6, 4), (3.7, 4)]
    bottom.add_patch(Polygon(area, fc="#b9dcee", alpha=0.5))
    bottom.plot([2.3, 3.7], [0, 4], color="#0072B2")
    bottom.scatter(x, y, c=np.where(classification, "#0072B2", "#D55E00"), s=18)
    bottom.set(xlim=(0, 6), ylim=(0, 4), xlabel="Measure X", ylabel="Measure Y")
    top.boxplot([x[~classification], x[classification]], orientation="horizontal",
                tick_labels=["Region A", "Region B"])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"classification_with_marginal_boxes.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
