"""模拟解剖图谱分区及多组着色的 Python 绘图示例。"""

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
    import matplotlib as mpl
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    from matplotlib.collections import PatchCollection

    part_vertices = {
        "R1": np.array([[0.12, 0.45], [0.36, 0.68], [0.55, 0.54], [0.44, 0.24], [0.18, 0.29]]),
        "R2": np.array([[0.55, 0.54], [0.73, 0.65], [0.88, 0.42], [0.78, 0.24], [0.44, 0.24]]),
    }
    results = {"Group A": {"R1": 0.85, "R2": 0.25}, "Group B": {"R1": 0.44}}
    norm = mpl.colors.Normalize(0, 1)
    cmap = mpl.colormaps["viridis"].with_extremes(bad="#dddddd")
    fig, axes = plt.subplots(1, 2, figsize=(7, 4), layout="constrained")
    for axis, (name, measurements) in zip(axes, results.items()):
        regions = PatchCollection([Polygon(shape) for shape in part_vertices.values()],
                                  cmap=cmap, norm=norm, edgecolor="0.3")
        regions.set_array(np.ma.masked_invalid([measurements.get(key, np.nan) for key in part_vertices]))
        axis.add_collection(regions)
        axis.autoscale_view()
        axis.set(aspect="equal", title=name)
        axis.set_axis_off()
    fig.colorbar(regions, ax=axes, label="Region value")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"anatomical_regions.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
