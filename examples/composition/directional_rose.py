"""等角分箱的方向玫瑰图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(15)

    angles = np.mod(
        np.concatenate([rng.vonmises(0.7, 3, 105), rng.vonmises(3.5, 5, 55)]),
        2 * np.pi,
    )
    edges = np.linspace(0, 2 * np.pi, 17)
    counts, _ = np.histogram(angles, bins=edges)
    centers = (edges[:-1] + edges[1:]) / 2
    fig, ax = plt.subplots(subplot_kw={"projection": "polar"}, figsize=(5, 4.5),
                           layout="constrained")
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    # Equal angles make sector area proportional to the square of the radius.
    # 角宽相同时，扇形面积与半径平方成正比。
    ax.bar(centers, np.sqrt(counts), width=np.diff(edges), align="center",
           facecolor="#56b4e9", edgecolor="white")
    tick_counts = np.arange(5, counts.max() + 1, 5)
    ax.set_yticks(np.sqrt(tick_counts), [str(value) for value in tick_counts])
    ax.set_rlabel_position(24)
    ax.set_title("Directional frequencies · sector area proportional to count", pad=18)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"directional_rose.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
