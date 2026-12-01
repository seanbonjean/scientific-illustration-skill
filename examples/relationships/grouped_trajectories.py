"""按组显示实验单位轨迹和缺测空档的 Python 绘图示例。"""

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

    rng = np.random.default_rng(23)

    time = np.arange(12)

    response = 2 + np.sin(time / 3) + time * 0.1

    fig, ax = plt.subplots(figsize=(6.8, 4.2), layout="constrained")
    for group_index, (label, color) in enumerate([("Group A", "#0072b2"), ("Group B", "#d55e00")]):
        for unit in range(8):
            trajectory = response + 0.4 * group_index + rng.normal(0, 0.28, size=len(time))
            if unit % 3 == 0:
                trajectory[5] = np.nan
            ax.plot(time, trajectory, "o-", color=color, alpha=0.40, ms=2.5,
                    label=label if unit == 0 else None)
    ax.set(xlabel="Time step", ylabel="Response")
    ax.legend(title="Experimental group")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"grouped_trajectories.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
