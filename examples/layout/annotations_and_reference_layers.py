"""注释图层、参考线、发散线、选区、文本和样式的 Python 绘图示例。"""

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
    from matplotlib.collections import LineCollection
    from matplotlib.patches import Ellipse, Rectangle

    rng = np.random.default_rng(44)

    fig, ax = plt.subplots(layout="constrained")
    x = np.linspace(0, 7, 30)
    y = 0.35 * x + rng.normal(0, 0.27, len(x))
    ax.scatter(x, y, alpha=0.65)
    ax.axline((0, 0), slope=0.35, linewidth=1, linestyle="--", color="0.4")
    ax.axvspan(4.6, 6.0, alpha=0.12, color="tab:blue")
    ax.add_patch(Rectangle((1.4, 0.1), 1.0, 0.85, fill=False, edgecolor="0.3"))
    ax.add_patch(Ellipse((3.0, 1.1), 1.0, 0.54, fill=False, edgecolor="tab:orange"))
    ax.annotate("Focus", (x[-1], y[-1]), xytext=(5.8, 3.0),
                bbox={"facecolor": "white", "edgecolor": "0.8"},
                arrowprops={"arrowstyle": "->", "connectionstyle": "arc3,rad=-0.25"})
    angle = np.deg2rad([0, 25, 54])
    anchor = np.array([0.9, 2.45])
    endpoints = anchor + 0.65 * np.column_stack([np.cos(angle), np.sin(angle)])
    segments = np.stack([np.broadcast_to(anchor, endpoints.shape), endpoints], axis=1)
    ax.add_collection(LineCollection(segments, colors="0.25", linewidths=0.9))
    ax.set(xlabel="Predictor", ylabel="Response")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"annotations_and_reference_layers.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
