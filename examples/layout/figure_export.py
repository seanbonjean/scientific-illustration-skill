"""导出设置的 Python 绘图示例。"""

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
    import matplotlib as mpl

    time = np.arange(5)

    with mpl.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none", "font.size": 9}):
        fig, ax = plt.subplots(figsize=(88 / 25.4, 62 / 25.4), layout="constrained")
        ax.plot(time, [3, 5, 5, 7, 8], "o-")
        ax.set(xlabel="Time", ylabel="Index")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"figure_export.{args.format}"
        fig.savefig(output, dpi=600, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
