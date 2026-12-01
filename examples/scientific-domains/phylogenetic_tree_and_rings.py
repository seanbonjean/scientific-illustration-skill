"""树形图、圆形系统发育树与多圈热图的 Python 绘图示例。"""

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
    import matplotlib as mpl
    import matplotlib.pyplot as plt
    from tree_geometry import tree_coordinates

    edges = [("root", "a", 0.2), ("root", "b", 0.28), ("a", "A1", 0.55),
             ("a", "A2", 0.40), ("a", "A3", 0.61), ("b", "c", 0.16),
             ("b", "B3", 0.52), ("c", "B1", 0.47), ("c", "B2", 0.26)]
    distance, leaf_position, names = tree_coordinates(edges)
    traits = pd.DataFrame({"trait": [0.9, 0.55, np.nan, 0.14, 0.38, 0.7],
                           "present": [1, 1, 0, 1, 0, 0],
                           "quality": [0.82, 0.61, 0.65, 0.53, 0.49, 0.75]},
                          index=["A1", "A2", "A3", "B1", "B2", "B3"]).reindex(names)
    children = {}
    for parent, child, _ in edges:
        children.setdefault(parent, []).append(child)
    fig = plt.figure(figsize=(10, 4.7), layout="constrained")
    linear_ax = fig.add_subplot(121)
    radial_ax = fig.add_subplot(122, projection="polar")
    angle_scale = 2 * np.pi / (len(names) + 0.7)
    max_distance = max(distance.values())
    for node, family_tips, tint in [("a", ["A1", "A2", "A3"], "#56B4E9"),
                                    ("b", ["B3", "B1", "B2"], "#E69F00")]:
        positions = [leaf_position[tip] for tip in family_tips]
        center_angle = 0.5 * (min(positions) + max(positions)) * angle_scale
        width = (max(positions) - min(positions) + 0.9) * angle_scale
        radial_ax.bar(center_angle, max_distance - distance[node], bottom=distance[node],
                      width=width, color=tint, alpha=0.16, zorder=0)
        radial_ax.scatter(leaf_position[node] * angle_scale, distance[node],
                          marker="D", color=tint, ec="0.25", s=25, zorder=4)
    for parent, descendants in children.items():
        rows = [leaf_position[child] for child in descendants]
        linear_ax.plot([distance[parent]] * 2, [min(rows), max(rows)], color="0.25", lw=1)
        arc = np.linspace(min(rows) * angle_scale, max(rows) * angle_scale, 60)
        radial_ax.plot(arc, np.full(len(arc), distance[parent]), color="0.25", lw=1)
        for child, row in zip(descendants, rows):
            radius = [distance[parent], distance[child]]
            linear_ax.plot(radius, [row, row], color="0.25", lw=1)
            radial_ax.plot([row * angle_scale] * 2, radius, color="0.25", lw=1)
    linear_ax.set(yticks=np.arange(len(names)), yticklabels=names,
                  xlabel="Root distance", title="Phylogram")
    linear_ax.invert_yaxis()
    angles = np.arange(len(names)) * angle_scale
    ring_width = 0.15 * max_distance
    radius = 1.09 * max_distance
    cmap = mpl.colormaps["viridis"].with_extremes(bad="#dddddd")
    norm = mpl.colors.Normalize(0, 1)
    radial_ax.bar(angles, ring_width, bottom=radius, width=0.95 * angle_scale,
                  color=cmap(norm(np.ma.masked_invalid(traits["trait"].to_numpy()))), edgecolor="white")
    radial_ax.bar(angles, ring_width, bottom=radius + ring_width, width=0.95 * angle_scale,
                  color=np.where(traits["present"], "#E69F00", "#ECECEC"), edgecolor="white")
    radial_ax.bar(angles, ring_width * traits["quality"], bottom=radius + 2.05 * ring_width,
                  width=0.62 * angle_scale, color="#56B4E9")
    radial_ax.set_xticks(angles, names)
    radial_ax.set(yticks=[], ylim=(0, radius + 3.2 * ring_width),
                  title="Trait · presence · quality (inside to outside)")
    radial_ax.grid(False)
    fig.colorbar(mpl.cm.ScalarMappable(norm=norm, cmap=cmap), ax=radial_ax, label="Trait value", shrink=0.67)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"phylogenetic_tree_and_rings.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
