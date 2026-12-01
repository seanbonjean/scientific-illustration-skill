"""置信条、眼形图与半眼图的 Python 绘图示例。"""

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
    from scipy import stats

    rng = np.random.default_rng(39)

    index = np.arange(3)

    labels = ["Control", "Treatment A", "Treatment B"]

    estimates = np.array([2.5, 3.0, 3.3])

    draws = [rng.normal(mean, scale, 600) for mean, scale in zip(estimates, [0.22, 0.30, 0.25])]

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), layout="constrained")
    support = np.linspace(1.5, 4.5, 300)
    densities = [stats.gaussian_kde(sample)(support) for sample in draws]
    peak = np.max(densities)
    for position, (sample, density) in enumerate(zip(draws, densities)):
        axes[0].imshow(density[np.newaxis, :],
                       extent=(support[0], support[-1], position - 0.22, position + 0.22),
                       aspect="auto", cmap="Blues", vmin=0, vmax=peak)
        thickness = 0.32 * density / peak
        interval = np.quantile(sample, [0.025, 0.975])
        for axis, is_eye in [(axes[1], True), (axes[2], False)]:
            baseline = position - thickness if is_eye else position
            axis.fill_between(support, baseline, position + thickness, alpha=0.45)
            axis.hlines(position, *interval, color="0.15", linewidth=2)
            axis.scatter(np.median(sample), position, color="0.15", s=13, zorder=3)
    for axis, title in zip(axes, ["Density strip", "Eye + 95% interval", "Half eye + 95% interval"]):
        axis.set(ylim=(-0.45, 2.5), xlim=(support[0], support[-1]),
                 yticks=index, yticklabels=labels, xlabel="Parameter", title=title)
        axis.set_aspect("auto")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"confidence_strips_and_eyes.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
