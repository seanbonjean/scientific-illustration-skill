"""网格地图内嵌小型时间序列的 Python 绘图示例。"""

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

    labels = np.array(["North Bay", "East Bay", "Upland", "Delta"])

    counts = np.array([12, 30, 18, 8])

    exposure = np.array([90, 120, 50, 80])

    rates = counts / exposure * 100

    time = np.arange(6)
    response = np.vstack([rates * multiplier for multiplier in [0.7, 0.9, 0.86, 1.02, 1.06, 1.1]]).T
    fig, axes = plt.subplots(2, 2, sharex=True, sharey=True, figsize=(6, 4),
                             layout="constrained")
    for axis, region, curve in zip(axes.flat, labels[[2, 3, 0, 1]], response[[2, 3, 0, 1]]):
        axis.set_facecolor("#edf6f8")
        axis.plot(time, curve, marker="o", ms=3, color="#0072b2")
        axis.set_title(region, fontsize=10)
        axis.set(ylim=(0, 42))
    fig.supxlabel("Time step")
    fig.supylabel("Events per 100")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"tilemap_time_series.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
