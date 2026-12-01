"""和弦图的 Python 绘图示例。"""

import argparse
from pathlib import Path
import sys


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    parser.add_argument("--format", choices=('png', 'pdf', 'svg'), default="png")
    args = parser.parse_args()

    import matplotlib

    matplotlib.use("Agg")

    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

    import numpy as np
    import matplotlib.pyplot as plt
    from flow_geometry import plot_chord

    names = ["A", "B", "C", "D"]

    links = np.array([[0, 3, 5, 2], [4, 0, 2, 0], [1, 2, 0, 5], [2, 1, 3, 0]])
    fig, axes = plt.subplots(1, 2, figsize=(8, 4), layout="constrained")
    plot_chord(axes[0], links, names, directed=True)
    plot_chord(axes[1], links + links.T, names, directed=False, gap_degrees=9)
    axes[0].set_title("Directed")
    axes[1].set_title("Undirected")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"chord_diagram.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
