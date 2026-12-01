"""箱线图、小提琴图、分组与分裂小提琴的 Python 绘图示例。"""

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

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    frame = pd.DataFrame([(group, value) for group, data in samples.items() for value in data],
                         columns=["group", "value"])

    violin_data = frame.assign(cohort=np.where(frame.groupby("group").cumcount() % 2, "Y", "X"))
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.5), layout="constrained")
    sns.boxplot(data=frame, x="group", y="value", whis=1.5, ax=axes[0])
    sns.violinplot(data=frame, x="group", y="value", inner="quart", cut=0, ax=axes[1])
    sns.violinplot(data=violin_data, x="group", y="value", hue="cohort",
                   split=True, inner=None, cut=0, ax=axes[2])
    sns.stripplot(data=violin_data, x="group", y="value", hue="cohort", dodge=True,
                  jitter=0.07, legend=False, alpha=0.45, size=3, ax=axes[2])

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"box_and_violin.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
