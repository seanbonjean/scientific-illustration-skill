"""区组图的 Python 绘图示例。"""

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

    site_labels = ["Station 1", "Station 2", "Station 3", "Station 4"]
    measured = np.array([[2.0, 2.3], [3.1, 3.8], [2.6, 3.0], [2.8, 2.5]])
    fig, ax = plt.subplots(layout="constrained")
    positions = np.arange(len(measured))
    ax.vlines(positions, measured.min(axis=1), measured.max(axis=1), color="0.4")
    ax.scatter(positions, measured[:, 0], color="tab:blue", label="Level 1")
    ax.scatter(positions, measured[:, 1], marker="s",
               color="tab:orange", label="Level 2")
    ax.set(xticks=np.arange(len(measured)), xticklabels=site_labels, ylabel="Block-level response")
    ax.legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"block_plot.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
