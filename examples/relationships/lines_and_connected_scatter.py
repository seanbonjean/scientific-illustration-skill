"""折线图、分组轨迹、路径与连接散点的 Python 绘图示例。"""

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

    time = np.arange(12)

    response = 2 + np.sin(time / 3) + time * 0.1

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
    response_with_gap = response.copy()
    response_with_gap[6] = np.nan
    axes[0].plot(time, response_with_gap, "o-", label="Series A")
    axes[0].plot(time, 0.6 * response + 0.8, "s--", label="Series B")
    axes[0].set(xlabel="Time", ylabel="Response")
    axes[0].legend()
    x_path, y_path = np.sin(time / 2), np.cos(time / 2) + time / 10
    axes[1].plot(x_path, y_path, "o-", alpha=0.7)
    axes[1].annotate("Start", (x_path[0], y_path[0]))
    axes[1].annotate("End", (x_path[-1], y_path[-1]))
    axes[1].set(xlabel="Metric X", ylabel="Metric Y")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"lines_and_connected_scatter.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
