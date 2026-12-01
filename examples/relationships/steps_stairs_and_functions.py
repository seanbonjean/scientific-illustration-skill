"""阶梯图、已分箱阶梯与数学函数线的 Python 绘图示例。"""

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

    fig, axes = plt.subplots(1, 3, figsize=(9, 3), layout="constrained")
    axes[0].step([0, 2, 5, 8], [1, 2, 1, 3], where="post")
    axes[1].stairs([4, 6, 3], edges=[0, 2, 3, 7], baseline=None)
    grid = np.linspace(0, 2 * np.pi, 250)
    axes[2].plot(grid, np.sin(grid))
    axes[2].axhline(0, color="0.5", linewidth=1)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"steps_stairs_and_functions.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
