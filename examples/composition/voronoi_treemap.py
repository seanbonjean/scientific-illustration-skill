"""加权 Voronoi 树图与分面的 Python 绘图示例。"""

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
    import pandas as pd
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    from matplotlib.axes import Axes
    from numpy.typing import NDArray
    from flow_geometry import weighted_voronoi_cells

    rng = np.random.default_rng(15)

    colors = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

    tree = pd.DataFrame(
        [("North", "X", "A", 16), ("North", "X", "B", 9),
         ("North", "Y", "C", 11), ("South", "Z", "D", 23),
         ("South", "Z", "E", 15), ("South", "W", "F", 18)],
        columns=["region", "class", "leaf", "weight"],
    )
    angles = np.linspace(0, 2 * np.pi, 36, endpoint=False)
    outer = np.column_stack([np.cos(angles), np.sin(angles)])
    levels = ["region", "class", "leaf"]
    class_colors = dict(zip(["X", "Y", "Z", "W"], colors))

    def draw_tree_level(axis: Axes, polygon: NDArray, rows: pd.DataFrame,
                        depth: int, color: str = "#BBBBBB") -> None:
        """Draw rows inside a parent polygon on axis. depth selects the active level and color is inherited."""
        subgroups = list(rows.groupby(levels[depth], sort=False))
        children = weighted_voronoi_cells(polygon, [data["weight"].sum() for _, data in subgroups], rng)
        for (name, data), child in zip(subgroups, children):
            child_color = class_colors.get(name, color) if depth == 1 else color
            if depth + 1 == len(levels):
                axis.add_patch(Polygon(child, facecolor=child_color, edgecolor="0.25"))
                axis.text(*child.mean(axis=0), name, ha="center", va="center")
            else:
                draw_tree_level(axis, child, data, depth + 1, child_color)
                axis.add_patch(Polygon(child, facecolor="none", edgecolor="0.2",
                                       linewidth=2 if depth == 0 else 0.9))

    fig, axes = plt.subplots(1, 2, figsize=(7, 4), layout="constrained")
    for axis, data, title in zip(axes, [tree, tree.assign(weight=[9, 15, 13, 15, 24, 11])],
                                 ["Trial A", "Trial B"]):
        draw_tree_level(axis, outer, data, 0)
        axis.set(xlim=(-1.06, 1.06), ylim=(-1.06, 1.06), aspect="equal",
                 title=f"{title} · total {data['weight'].sum()}")
        axis.set_axis_off()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"voronoi_treemap.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
