"""条带点图、蜂群图与 Sina 密度抖动图的 Python 绘图示例。"""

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
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from scipy import stats

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    frame = pd.DataFrame([(group, value) for group, data in samples.items() for value in data],
                         columns=["group", "value"])

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.5), layout="constrained")
    sns.stripplot(data=frame, x="group", y="value", jitter=0.15, ax=axes[0])
    sns.swarmplot(data=frame, x="group", y="value", size=3.5, ax=axes[1])
    for center, data in enumerate(samples.values()):
        local_density = stats.gaussian_kde(data)(data)
        spread = 0.28 * local_density / local_density.max()
        axes[2].scatter(center + rng.uniform(-1, 1, len(data)) * spread, data, s=14)
    axes[2].set_xticks(range(len(samples)), samples)
    axes[2].set_ylabel("Value")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"strip_swarm_and_sina.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
