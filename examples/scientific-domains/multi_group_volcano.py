"""横、纵及极坐标多组火山图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(83)

    group_names = ["Set A", "Set B", "Set C", "Set D"]
    palette = ["#56B4E9", "#E69F00", "#009E73", "#CC79A7"]
    fig = plt.figure(figsize=(12, 4), layout="constrained")
    vertical = fig.add_subplot(131)
    horizontal = fig.add_subplot(132)
    ring = fig.add_subplot(133, projection="polar")
    spacing = 2 * np.pi / len(group_names)
    baseline = 4.0
    for index, (name, tint) in enumerate(zip(group_names, palette)):
        effects = rng.normal(0.13 * index, 0.72, 60)
        adjusted = 10**(-rng.uniform(0, 3, 60))
        is_significant = adjusted < 0.05
        point_color = np.where(is_significant, "#D55E00", "0.45")
        offset = rng.uniform(-0.30, 0.30, len(effects))
        low, high = effects.min(), effects.max()
        vertical.bar(index, high - low, bottom=low, width=0.72, color="0.92")
        horizontal.barh(index, high - low, left=low, height=0.72, color="0.92")
        vertical.bar(index, 0.13, bottom=-0.065, width=0.72, color=tint)
        horizontal.barh(index, 0.13, left=-0.065, height=0.72, color=tint)
        vertical.scatter(index + offset, effects, c=point_color, s=9)
        horizontal.scatter(effects, index + offset, c=point_color, s=9)
        ring.bar(index * spacing, high - low, bottom=baseline + low, width=0.82 * spacing, color="0.92")
        ring.bar(index * spacing, 0.13, bottom=baseline - 0.065, width=0.82 * spacing, color=tint)
        ring.scatter((index + offset) * spacing, baseline + effects, c=point_color, s=9)
    vertical.set(xticks=range(len(group_names)), xticklabels=group_names, ylabel="Signed effect", ylim=(-3, 3))
    horizontal.set(yticks=range(len(group_names)), yticklabels=group_names, xlabel="Signed effect", xlim=(-3, 3))
    ring.set_xticks(np.arange(len(group_names)) * spacing, group_names)
    ring.set(ylim=(0, 7.1), yticks=[2, 4, 6], yticklabels=["−2", "0", "+2"])
    fig.suptitle("Orange: adjusted p < 0.05")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"multi_group_volcano.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
