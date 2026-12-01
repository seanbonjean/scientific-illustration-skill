"""交互式散点矩阵的 Python 绘图示例。"""

import argparse
from pathlib import Path


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    args = parser.parse_args()


    import numpy as np
    import pandas as pd
    import plotly.express as px

    rng = np.random.default_rng(23)

    x = rng.normal(size=140)

    y = 0.6 * x + rng.normal(scale=0.65, size=len(x))

    z = rng.gamma(3, 2, len(x))

    group = np.where(z > 5, "Set A", "Set B")

    points = pd.DataFrame({"x": x, "y": y, "weight": z, "group": group})

    features = points[["x", "y", "weight"]].assign(extra=0.65 * y + rng.normal(size=len(x)))

    interactive = px.scatter_matrix(features.assign(group=group),
                                    dimensions=list(features.columns), color="group")
    interactive.update_traces(diagonal_visible=False)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "scatter_matrix_interactive.html"
    interactive.write_html(str(output), include_plotlyjs=True)
    print(output.resolve())


if __name__ == "__main__":
    main()
