"""分组山峦图的 Python 绘图示例。"""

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
    from scipy import stats

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    frame = pd.DataFrame([(group, value) for group, data in samples.items() for value in data],
                         columns=["group", "value"])

    all_values = frame["value"].to_numpy()

    fig, ax = plt.subplots(figsize=(6.6, 4), layout="constrained")
    support = np.linspace(all_values.min() - 2.0, all_values.max() + 2.0, 260)
    for baseline, (name, original) in enumerate(samples.items()):
        comparison = rng.normal(original.mean() + 0.4, original.std(ddof=1) * 1.13, len(original))
        for values, color, label in [(original, "#0072b2", "Group 1"),
                                     (comparison, "#d55e00", "Group 2")]:
            density = stats.gaussian_kde(values)(support)
            ax.fill_between(support, baseline, baseline + 2.1 * density, color=color, alpha=0.17)
            ax.plot(support, baseline + 2.1 * density, color=color, lw=1.1,
                    label=label if baseline == 0 else None)
    ax.set(yticks=range(len(samples)), yticklabels=list(samples), xlabel="Value")
    ax.legend(loc="upper left")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"grouped_ridgeline.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
