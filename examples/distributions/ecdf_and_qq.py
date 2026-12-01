"""经验累积分布图与 Q-Q 图的 Python 绘图示例。"""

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

    fig, axes = plt.subplots(1, 2, layout="constrained")
    sns.ecdfplot(data=frame, x="value", hue="group", ax=axes[0])
    (theoretical, observed), (slope, intercept, _) = stats.probplot(samples["A"], dist="norm")
    axes[1].scatter(theoretical, observed)
    axes[1].plot(theoretical, intercept + slope * theoretical, color="0.4")
    axes[1].set(xlabel="Normal quantiles", ylabel="Observed quantiles")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"ecdf_and_qq.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
