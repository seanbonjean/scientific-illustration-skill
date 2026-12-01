"""按完整路径绘制三阶段分面冲积图的 Python 绘图示例。"""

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

    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    from flow_geometry import plot_alluvial

    colors = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

    paths = [("First A", "Mid X", "Last Y"), ("First A", "Mid Z", "Last Y"),
             ("First B", "Mid X", "Last Z"), ("First B", "Mid Z", "Last X")]

    path_weights = [14, 9, 11, 6]

    cohort_weights = [path_weights, [4, 0, 6, 9]]
    node_order = [list(dict.fromkeys(path[stage] for path in paths)) for stage in range(3)]
    path_colors = dict(zip(paths, colors))
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(10, 4), layout="constrained")
    for axis, counts, title in zip(axes, cohort_weights, ["Cohort 1", "Cohort 2"]):
        present = [(path, count) for path, count in zip(paths, counts) if count > 0]
        observed_paths, weights = zip(*present)
        plot_alluvial(axis, observed_paths, weights, ["Entry", "Transition", "Outcome"],
                      stage_order=node_order, path_colors=path_colors, gap=2)
        axis.set_title(f"{title} · n={sum(counts)}")
    fig.legend(handles=[Patch(fc=color, label=" → ".join(path)) for path, color in path_colors.items()],
               loc="outside lower center", ncols=2, fontsize=8)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"alluvial_paths.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
