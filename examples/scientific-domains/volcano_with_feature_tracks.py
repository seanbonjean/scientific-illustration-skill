"""带特征短线轨的火山图的 Python 绘图示例。"""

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

    rng = np.random.default_rng(83)

    targets = pd.DataFrame({
        "feature": [f"F{index + 1}" for index in range(120)],
        "effect": rng.normal(0, 1.3, 120),
        "q": 10**(-rng.uniform(0.05, 5.2, 120)),
        "contrast": np.repeat(["Contrast A", "Contrast B", "Contrast C"], 40),
    })

    targets["log_q"] = -np.log10(targets["q"])

    cutoff, q_limit = 1.0, 0.05

    part = targets.loc[targets["contrast"].eq("Contrast A")]
    track_sets = [set(part["feature"].iloc[::3]), set(part["feature"].iloc[1::4])]
    fig, (volcano_ax, track_ax) = plt.subplots(2, 1, sharex=True, height_ratios=[5, 1],
                                              figsize=(6.3, 4.8), layout="constrained")
    volcano_ax.scatter(part["effect"], part["log_q"], color="0.35", alpha=0.64, s=16)
    limit = float(part["effect"].abs().max()) * 1.07
    threshold = -np.log10(q_limit)
    for span, color in [((-limit, -cutoff), "#0072B2"), ((cutoff, limit), "#D55E00")]:
        volcano_ax.fill_between(span, threshold, 5.5, color=color, alpha=0.12)
    volcano_ax.axhline(threshold, color="0.4", ls="--")
    volcano_ax.set(ylim=(0, 5.5), ylabel="−log10(adjusted p)")
    for baseline, (members, color) in enumerate(zip(track_sets, ["#009E73", "#CC79A7"])):
        positions = part.loc[part["feature"].isin(members), "effect"]
        track_ax.eventplot(positions, lineoffsets=baseline, linelengths=0.62, colors=color)
    track_ax.set(xlim=(-limit, limit), yticks=[0, 1], yticklabels=["Set A", "Set B"], xlabel="Effect")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"volcano_with_feature_tracks.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
