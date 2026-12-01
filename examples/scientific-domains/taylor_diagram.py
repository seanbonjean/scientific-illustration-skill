"""泰勒图的 Python 绘图示例。"""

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
    from matplotlib.ticker import MaxNLocator

    rng = np.random.default_rng(83)

    reference = rng.normal(size=100)
    models = {"Run A": 0.9 * reference + rng.normal(0, 0.3, 100),
              "Run B": 0.6 * reference + rng.normal(0, 0.8, 100),
              "Run C": -0.5 * reference + rng.normal(0, 0.75, 100)}
    common_mask = np.all(np.isfinite(np.column_stack([reference, *models.values()])), axis=1)
    observed = reference[common_mask]
    standard = observed.std(ddof=0)
    if standard <= 0:
        raise ValueError("A nonconstant reference is required.")
    summary = [(name, stats.pearsonr(observed, pred[common_mask]).statistic,
                pred[common_mask].std(ddof=0) / standard) for name, pred in models.items()]
    if any(not np.isfinite(correlation) for _, correlation, _ in summary):
        raise ValueError("Model-reference correlation must be defined.")
    max_theta = 180 if min(correlation for _, correlation, _ in summary) < 0 else 90
    max_radius = max(1.55, max(radius for _, _, radius in summary) * 1.16)
    theta, radius = np.meshgrid(np.linspace(0, np.deg2rad(max_theta), 180),
                                np.linspace(0, max_radius, 150))
    centered_rms = np.sqrt(np.maximum(0, 1 + radius**2 - 2 * radius * np.cos(theta)))
    fig, ax = plt.subplots(subplot_kw={"projection": "polar"}, layout="constrained")
    ax.set(thetamin=0, thetamax=max_theta, ylim=(0, max_radius))
    corr_ticks = [1, 0.95, 0.75, 0.5, 0, -0.5, -0.75, -1] if max_theta == 180 else [1, 0.95, 0.75, 0.5, 0]
    ax.set_thetagrids(np.rad2deg(np.arccos(corr_ticks)), [str(tick) for tick in corr_ticks])
    lines = ax.contour(theta, radius, centered_rms, levels=[0.4, 0.8, 1.2, 1.6, 2.0],
                       colors="0.5", linestyles="dotted", linewidths=0.85)
    ax.clabel(lines, fmt="%.1f", fontsize=7)

    radial_ticks = MaxNLocator(nbins=4).tick_values(0, max_radius)
    ax.set_rticks(radial_ticks[(radial_ticks > 0) & (radial_ticks <= max_radius)])
    ax.scatter(0, 1, color="black", marker="*", s=75, label="Reference", clip_on=False)
    for name, correlation, deviation in summary:
        ax.scatter(np.arccos(np.clip(correlation, -1, 1)), deviation, s=42, label=name)
    ax.set_title("Pearson r (angle) · SD / reference SD (radius)\nNormalized cRMSD (dotted contours)", pad=14)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.03), ncols=4, fontsize=8)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"taylor_diagram.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
