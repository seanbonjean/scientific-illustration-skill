"""环状柱形与中心统计组合的 Python 绘图示例。"""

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

    fig, polar = plt.subplots(figsize=(6, 5.3), subplot_kw={"projection": "polar"},
                               layout="constrained")
    theta = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    outer = np.array([3, 6, 5, 4, 7, 6, 4, 6])
    polar.bar(theta, outer, bottom=7, width=0.48,
              color=["#56B4E9"] * 4 + ["#E69F00"] * 4)
    polar.set(ylim=(0, 15), yticks=[7, 10, 13], yticklabels=["0", "3", "6"], rlabel_position=14)
    polar.set_xticks(theta, [f"Site {i+1}" for i in range(8)])
    center = polar.inset_axes([0.36, 0.36, 0.28, 0.28])
    center.set_facecolor("white")
    center.bar([0, 1, 2], [2.2, 3.1, 3.3], yerr=[0.25, 0.4, 0.2],
               color="#BFD7EA", capsize=2)
    center.plot([0, 1, 2], [2.0, 2.9, 3.5], "o--", color="#D55E00", ms=3)
    center.set_xticks([0, 1, 2], ["A", "B", "C"])
    center.tick_params(labelsize=7)
    center.set_title("Group means", fontsize=8)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"radial_bars_with_inset.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
