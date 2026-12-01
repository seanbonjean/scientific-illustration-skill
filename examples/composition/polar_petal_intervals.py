"""带误差棒的分面花瓣图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(15)

    names = ["A", "B", "C", "D"]

    colors = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

    fig, axes = plt.subplots(2, 2, subplot_kw={"projection": "polar"}, figsize=(7, 6),
                             layout="constrained")
    theta = np.linspace(0, 2 * np.pi, len(names), endpoint=False)
    for facet, axis in enumerate(axes.ravel()):
        radial = rng.uniform(0.8, 3.6, len(names))
        radial_error = rng.uniform(0.12, 0.35, len(names))
        axis.bar(theta, radial, width=0.48, color=colors[facet], alpha=0.8)
        axis.errorbar(theta, radial, yerr=radial_error, fmt="none", color="0.2", capsize=2)
        axis.set_xticks(theta, names)
        axis.set(ylim=(0, 4.5), title=f"Group {1 + facet}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"polar_petal_intervals.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
