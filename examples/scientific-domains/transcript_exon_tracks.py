"""转录本外显子与内含子结构图的 Python 绘图示例。"""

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

    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch

    tracks = [
        ("Transcript A", "+", [(80, 155), (240, 315), (490, 600)]),
        ("Transcript B", "+", [(80, 128), (330, 430), (490, 578)]),
        ("Transcript C", "-", [(150, 198), (290, 365), (456, 560)]),
    ]
    fig, ax = plt.subplots(figsize=(7, 3.2), layout="constrained")
    for row, (name, strand, intervals) in enumerate(tracks):
        lower = intervals[0][0]
        upper = intervals[-1][1]
        color = "#0072b2" if strand == "+" else "#d55e00"
        ax.hlines(row, lower, upper, color=color, lw=0.8)
        ax.broken_barh([(left, right - left) for left, right in intervals],
                       (row - 0.15, 0.30), fc=color, ec="0.25", lw=0.5)
        for (_, gap_start), (gap_end, _) in zip(intervals, intervals[1:]):
            start, stop = (gap_start, gap_end) if strand == "+" else (gap_end, gap_start)
            ax.add_patch(FancyArrowPatch((start, row), (stop, row), arrowstyle="->",
                                        mutation_scale=11, shrinkA=3, shrinkB=5, color=color))
        endpoint = upper if strand == "+" else lower
        ax.text(endpoint + (12 if strand == "+" else -12), row, strand,
                ha="left" if strand == "+" else "right", va="center", color=color)
    ax.set(xlim=(40, 650), ylim=(-0.5, len(tracks) - 0.5),
           yticks=range(len(tracks)), yticklabels=[entry[0] for entry in tracks],
           xlabel="Reference position (bp)")
    ax.invert_yaxis()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"transcript_exon_tracks.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
