"""Desikan–Killiany 脑区图谱与数值色标的 Python 绘图示例。"""

import argparse
from pathlib import Path


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    parser.add_argument("--format", choices=('png', 'pdf', 'svg'), default="png")
    parser.add_argument("--subjects-dir", type=Path, required=True,
                        help="包含本地 FreeSurfer 受试者目录的路径")
    parser.add_argument("--subject", default="fsaverage", help="subjects-dir 下的目录名")
    parser.add_argument("--measurements", type=Path, help="可选 CSV 文件，列为 region,value")
    args = parser.parse_args()

    import matplotlib

    matplotlib.use("Agg")

    import numpy as np
    import matplotlib as mpl
    import matplotlib.pyplot as plt
    import csv
    import mne

    regions = mne.read_labels_from_annot(
        args.subject, parc="aparc", hemi="both", subjects_dir=args.subjects_dir, verbose=False
    )
    roi_names = sorted(region.name for region in regions if not region.name.startswith("unknown"))
    measurement_label = "Simulated region value"
    if args.measurements is None:
        measures = dict(zip(roi_names, np.linspace(0, 1, len(roi_names))))
    else:
        with args.measurements.open(encoding="utf-8-sig", newline="") as file:
            records = csv.DictReader(file)
            if not {"region", "value"}.issubset(records.fieldnames or []):
                raise ValueError("The CSV needs region and value columns.")
            measures = {}
            for record in records:
                name = record["region"].strip()
                value = float(record["value"])
                if name in measures or name not in roi_names or not np.isfinite(value):
                    raise ValueError(f"Invalid, duplicate, or atlas-incompatible region: {name!r}")
                measures[name] = value
        measurement_label = "Region value"
    if not measures:
        raise ValueError("The selected atlas and CSV must contain at least one measured region.")
    low = min(measures.values())
    high = max(measures.values())
    if low == high:
        margin = max(1, abs(low)) * 0.05
        low, high = low - margin, high + margin
    scale = mpl.colors.Normalize(low, high)
    cmap = mpl.colormaps["viridis"]

    brain = mne.viz.Brain(args.subject, hemi="split", surf="inflated",
                          subjects_dir=args.subjects_dir, views=["lateral", "medial"],
                          background="white", size=(1000, 620))
    try:
        for region in regions:
            if region.name in measures:
                brain.add_label(region, color=cmap(scale(measures[region.name]))[:3], alpha=1)
        pixels = brain.screenshot(mode="rgb")
    finally:
        brain.close()

    fig, ax = plt.subplots(figsize=(8, 5.5), layout="constrained")
    ax.imshow(pixels)
    ax.set_axis_off()
    ax.set_title("Desikan–Killiany cortical parcels")
    fig.colorbar(mpl.cm.ScalarMappable(norm=scale, cmap=cmap), ax=ax,
                 location="bottom", shrink=0.65, label=measurement_label)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"desikan_killiany_atlas.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
