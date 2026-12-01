"""边缘短线图与事件栅格的 Python 绘图示例。"""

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
    import seaborn as sns

    rng = np.random.default_rng(71)

    samples = {"A": rng.normal(10, 1.3, 34), "B": rng.normal(11, 1.5, 38),
               "C": rng.normal(12, 1.2, 30)}

    fig, axes = plt.subplots(1, 2, figsize=(8, 3), layout="constrained")
    sns.kdeplot(x=samples["A"], ax=axes[0])
    sns.rugplot(x=samples["A"], height=0.08, ax=axes[0])
    event_times = [np.sort(rng.uniform(0, 30, count)) for count in [12, 7, 16, 10]]
    axes[1].eventplot(event_times, lineoffsets=np.arange(len(event_times)), linelengths=0.65)
    axes[1].set(xlabel="Time (s)", ylabel="Trial")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"rug_and_event_raster.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
