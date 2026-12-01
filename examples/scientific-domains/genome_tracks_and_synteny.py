"""基因结构、GC 曲线和同源区段比较的 Python 绘图示例。"""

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
    from matplotlib.patches import Polygon

    rng = np.random.default_rng(83)

    features = [("Track 1", 100, 330, "+", "A"), ("Track 1", 420, 610, "-", "B"),
                ("Track 1", 690, 860, "+", "C"), ("Track 2", 170, 380, "+", "A"),
                ("Track 2", 475, 670, "+", "B"), ("Track 2", 740, 930, "+", "C")]
    anchors = {"Track 1": 1.5, "Track 2": 0.5}
    palette = {"A": "#0072B2", "B": "#E69F00", "C": "#009E73"}
    synteny = [(100, 330, 170, 380), (420, 610, 475, 670), (690, 860, 740, 930)]
    fig, (ax, gc_axis) = plt.subplots(2, 1, sharex=True, height_ratios=[3, 1], layout="constrained")
    for start1, stop1, start2, stop2 in synteny:
        ax.add_patch(Polygon([(start1, 1.43), (stop1, 1.43), (stop2, 0.57), (start2, 0.57)],
                             facecolor="0.5", edgecolor="none", alpha=0.2))
    for baseline in anchors.values():
        ax.hlines(baseline, 0, 1000, color="0.35", linewidth=0.7)
    for track, start, end, strand, family in features:
        center = anchors[track]
        tail, tip = (start, end) if strand == "+" else (end, start)
        shoulder = tip - np.sign(tip - tail) * min(43, (end - start) * 0.36)
        shape = [(tail, center - 0.07), (shoulder, center - 0.07), (tip, center),
                 (shoulder, center + 0.07), (tail, center + 0.07)]
        ax.add_patch(Polygon(shape, facecolor=palette[family], edgecolor="0.25"))
        ax.text((start + end) / 2, center + 0.14, family, ha="center", fontsize=8)
    ax.set(xlim=(0, 1000), ylim=(0.16, 1.95), yticks=list(anchors.values()), yticklabels=list(anchors))
    window_centers = np.arange(25, 1000, 25)
    gc_percent = 45 + 5 * np.sin(window_centers / 142) + rng.normal(0, 1.5, len(window_centers))
    gc_axis.plot(window_centers, gc_percent, color="#D55E00")
    gc_axis.set(xlabel="Position (bp)", ylabel="GC (%)")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"genome_tracks_and_synteny.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
