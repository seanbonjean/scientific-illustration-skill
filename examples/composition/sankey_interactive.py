"""交互式桑基图的 Python 绘图示例。"""

import argparse
from pathlib import Path


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    args = parser.parse_args()


    from collections import Counter
    import plotly.graph_objects as go

    paths = [("First A", "Mid X", "Last Y"), ("First A", "Mid Z", "Last Y"),
             ("First B", "Mid X", "Last Z"), ("First B", "Mid Z", "Last X")]

    path_weights = [14, 9, 11, 6]

    bands = Counter()
    for path, weight in zip(paths, path_weights):
        for stage, (source, destination) in enumerate(zip(path, path[1:])):
            bands[((stage, source), (stage + 1, destination))] += weight
    nodes = list(dict.fromkeys(node for edge in bands for node in edge))
    node_ids = {node: index for index, node in enumerate(nodes)}
    interactive = go.Figure(go.Sankey(
        node={"label": [f"{stage + 1}: {label}" for stage, label in nodes]},
        link={"source": [node_ids[source] for source, _ in bands],
              "target": [node_ids[target] for _, target in bands],
              "value": list(bands.values())},
    ))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "sankey_interactive.html"
    interactive.write_html(str(output), include_plotlyjs=True)
    print(output.resolve())


if __name__ == "__main__":
    main()
