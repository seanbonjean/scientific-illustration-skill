"""Bland–Altman 一致性图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(39)

    method_a = rng.normal(6, 1, 30)
    method_b = method_a + rng.normal(-0.2, 0.35, 30)
    means = (method_a + method_b) / 2
    differences = method_a - method_b
    bias = differences.mean()
    agreement_width = 1.96 * differences.std(ddof=1)
    fig, ax = plt.subplots(layout="constrained")
    ax.scatter(means, differences, s=20)
    ax.axhline(bias, color="black", label="Mean difference")
    ax.axhline(bias + agreement_width, color="0.4", linestyle="--", label="Limits of agreement")
    ax.axhline(bias - agreement_width, color="0.4", linestyle="--")
    ax.set(xlabel="Mean of methods", ylabel="A − B")
    ax.legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"bland_altman.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
