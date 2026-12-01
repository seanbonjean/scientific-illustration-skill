"""Tree coordinates shared by rectangular and circular phylogenetic plots."""

from collections.abc import Sequence


def tree_coordinates(
    edges: Sequence[tuple[str, str, float]],
) -> tuple[dict[str, float], dict[str, float], list[str]]:
    """Return root distances, leaf-axis positions, and traversal-ordered tips.

    edges contains (parent ID, child ID, nonnegative branch length) triples.
    The ordering of siblings in edges sets the order of displayed leaves.
    """
    from math import isfinite

    children: dict[str, list[tuple[str, float]]] = {}
    parents: dict[str, str] = {}
    for parent, child, length in edges:
        if child in parents or not isfinite(length) or length < 0:
            raise ValueError("Each child needs one parent and a nonnegative finite length.")
        parents[child] = parent
        children.setdefault(parent, []).append((child, length))
    roots = set(children) - set(parents)
    if len(roots) != 1:
        raise ValueError("Expected exactly one root.")
    depths: dict[str, float] = {}
    positions: dict[str, float] = {}
    tip_names: list[str] = []

    def locate(node: str, distance: float) -> float:
        """Place node at cumulative distance from the root and return its leaf-axis position."""
        if node in depths:
            raise ValueError("Expected an acyclic tree.")
        depths[node] = distance
        if node in children:
            child_positions = [locate(child, distance + length) for child, length in children[node]]
            positions[node] = (child_positions[0] + child_positions[-1]) / 2
        else:
            positions[node] = float(len(tip_names))
            tip_names.append(node)
        return positions[node]

    locate(roots.pop(), 0.0)
    if len(depths) != len(parents) + 1:
        raise ValueError("The supplied edges contain a disconnected component.")
    return depths, positions, tip_names
