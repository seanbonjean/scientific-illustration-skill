"""染色体核型示意图和 CNV 轨道的 Python 绘图示例。"""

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
    from matplotlib.patches import Patch

    lengths = {"chr1": 98, "chr2": 79, "chr3": 62}
    bands = {"chr1": [(0, 22), (34, 20), (72, 17)], "chr2": [(5, 18), (42, 20)],
             "chr3": [(9, 13), (37, 11)]}
    cnv = {"chr1": [(12, 11, "Gain"), (53, 6, "Loss")],
           "chr2": [(22, 10, "Gain")], "chr3": [(33, 9, "Loss")]}
    palette = {"Gain": "tab:orange", "Loss": "tab:blue"}
    fig, ax = plt.subplots(layout="constrained")
    for row, (chromosome, length) in enumerate(lengths.items()):
        position = row * 1.5
        ax.broken_barh([(0, length)], (position, 0.29), fc="0.85", ec="0.35")
        ax.broken_barh(bands[chromosome], (position, 0.29), fc="0.4")
        for start, span, call in cnv[chromosome]:
            shift = 0.34 if call == "Gain" else -0.20
            ax.broken_barh([(start, span)], (position + shift, 0.13), fc=palette[call])
    ax.set(yticks=1.5 * np.arange(len(lengths)) + 0.145, yticklabels=list(lengths),
           xlim=(0, 103), xlabel="Position (Mb)")
    ax.invert_yaxis()
    ax.legend(handles=[Patch(fc=value, label=key) for key, value in palette.items()])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"karyotype_and_cnv.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
