"""饼图、圆环图与嵌套圆环的 Python 绘图示例。"""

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

    names = ["A", "B", "C", "D"]

    parts = np.array([22, 18, 28, 32])

    colors = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), layout="constrained")
    axes[0].pie(parts, labels=names, colors=colors, autopct="%.0f%%", startangle=90)
    axes[1].pie(parts, labels=names, colors=colors, wedgeprops={"width": 0.34}, startangle=90)
    axes[1].text(0, 0, f"n={parts.sum()}", ha="center", va="center")
    axes[2].pie(parts, radius=1, colors=colors, startangle=90,
                wedgeprops={"width": 0.27, "edgecolor": "white"})
    axes[2].pie([parts[:2].sum(), parts[2:].sum()], labels=["A + B", "C + D"], radius=0.71,
                labeldistance=0.47, colors=["#A6CEE3", "#B2DF8A"], startangle=90,
                wedgeprops={"width": 0.28, "edgecolor": "white"})

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"pie_and_donut.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
