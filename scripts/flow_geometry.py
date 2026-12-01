"""Matplotlib geometry for weighted flow diagrams and small Voronoi treemaps."""

from collections.abc import Mapping, Sequence

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.patches import FancyArrowPatch, PathPatch, Rectangle, Wedge
from matplotlib.path import Path
from numpy.typing import NDArray
from scipy.optimize import least_squares


def plot_alluvial(
    axis: Axes,
    paths: Sequence[Sequence[str]],
    weights: Sequence[float],
    stage_names: Sequence[str],
    *,
    stage_order: Sequence[Sequence[str]] | None = None,
    path_colors: Mapping[tuple[str, ...], str | tuple[float, ...]] | None = None,
    gap: float = 1.0,
) -> Axes:
    """Draw path-preserving ribbons on axis, the target plot.

    paths holds categorical states in stage order for each complete trajectory.
    weights gives positive ribbon thickness in original units. stage_names names each x position.
    stage_order sets an optional bottom-to-top node order per stage. path_colors maps full paths
    to colors. gap is the vertical gap between nodes, in the same units as weights.
    """
    stages = len(stage_names)
    weights = np.asarray(weights, dtype=float)
    if (stages < 2 or len(paths) == 0 or weights.shape != (len(paths),)
            or any(len(row) != stages for row in paths)
            or not np.isfinite(weights).all() or (weights <= 0).any()
            or not np.isfinite(gap) or gap < 0):
        raise ValueError("Supply complete paths, one positive weight per path, and a finite gap.")
    if stage_order is not None and len(stage_order) != stages:
        raise ValueError("Stage order must have one label sequence per stage.")
    bottoms = np.empty((len(paths), stages))
    paths_as_keys = [tuple(row) for row in paths]
    if path_colors is None:
        path_colors = {
            path: plt.get_cmap("tab20")(index % 20)
            for index, path in enumerate(dict.fromkeys(paths_as_keys))
        }
    half_width = 0.085
    for stage in range(stages):
        members_by_label: dict[str, list[int]] = {}
        for index, row in enumerate(paths):
            members_by_label.setdefault(row[stage], []).append(index)
        ordered_labels = list(members_by_label)
        if stage_order is not None:
            desired = list(stage_order[stage])
            if not set(ordered_labels).issubset(desired) or len(set(desired)) != len(desired):
                raise ValueError("Each stage order must include each of its states exactly once.")
            ordered_labels = [label for label in desired if label in members_by_label]
        cursor = 0.0
        for label in ordered_labels:
            members = members_by_label[label]
            height = weights[members].sum()
            bottoms[members, stage] = cursor + np.r_[0, np.cumsum(weights[members][:-1])]
            axis.add_patch(Rectangle((stage - half_width, cursor), 2 * half_width, height,
                                     facecolor="none", edgecolor="#424242", lw=0.85, zorder=3))
            axis.text(stage, cursor + height / 2, str(label), ha="center", va="center",
                      fontsize=8, zorder=4, bbox={"fc": "white", "ec": "none", "alpha": 0.72, "pad": 0.6})
            cursor += height + gap

    for index, (path, thickness) in enumerate(zip(paths_as_keys, weights)):
        path_color = path_colors[path]
        for stage in range(stages):
            axis.add_patch(Rectangle((stage - half_width, bottoms[index, stage]),
                                     2 * half_width, thickness, fc=path_color,
                                     ec="white", lw=0.3, alpha=0.67, zorder=2))
        for stage in range(stages - 1):
            x_start = stage + half_width
            x_end = stage + 1 - half_width
            x_middle = (x_start + x_end) / 2
            y_start, y_end = bottoms[index, stage:stage + 2]
            ribbon = Path(
                [(x_start, y_start), (x_middle, y_start), (x_middle, y_end), (x_end, y_end),
                 (x_end, y_end + thickness), (x_middle, y_end + thickness),
                 (x_middle, y_start + thickness), (x_start, y_start + thickness),
                 (x_start, y_start)],
                [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.LINETO,
                 Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CLOSEPOLY],
            )
            axis.add_patch(PathPatch(ribbon, fc=path_color, ec="white", lw=0.35, alpha=0.67))
    axis.set(xlim=(-0.22, stages - 0.78), xticks=range(stages), xticklabels=stage_names, yticks=[])
    axis.autoscale_view(scalex=False)
    axis.tick_params(axis="x", length=0)
    for spine in axis.spines.values():
        spine.set_visible(False)
    return axis


def plot_chord(
    axis: Axes,
    weights: NDArray,
    labels: Sequence[str],
    *,
    directed: bool = True,
    gap_degrees: float = 6,
) -> Axes:
    """Draw a square link-weight matrix on axis, the target plot.

    weights uses matching source rows and destination columns. labels names both axes.
    directed uses every directed weight and marks the receiver. For undirected,
    pass a symmetric matrix; each pair is drawn once. gap_degrees separates sectors.
    """
    weights = np.asarray(weights, dtype=float)
    size = len(labels)
    if (size < 2 or weights.shape != (size, size) or (weights < 0).any()
            or not np.isfinite(weights).all() or not 0 <= gap_degrees < 360 / size):
        raise ValueError("Supply a finite nonnegative square matrix and a valid sector gap.")
    if not directed and not np.allclose(weights, weights.T):
        raise ValueError("Undirected chord input must be symmetric.")
    edges = weights if directed else np.triu(weights)
    totals = edges.sum(axis=0) + edges.sum(axis=1)
    if (totals <= 0).any():
        raise ValueError("Each sector needs a positive incoming or outgoing weight.")
    gap = np.deg2rad(gap_degrees)
    extent = (2 * np.pi - size * gap) / totals.sum()
    starts = np.r_[0, np.cumsum(totals[:-1] * extent + gap)]
    colors = [plt.get_cmap("tab20")(index % 20) for index in range(size)]
    cursor = starts.copy()
    for source, target in zip(*np.nonzero(edges)):
        width = edges[source, target] * extent
        start, stop = cursor[source], cursor[source] + width
        cursor[source] = stop
        end, finish = cursor[target], cursor[target] + width
        cursor[target] = finish
        source_angles = np.linspace(start, stop, 18)
        target_angles = np.linspace(end, finish, 18)
        source_arc = np.column_stack([np.cos(source_angles), np.sin(source_angles)])
        target_arc = np.column_stack([np.cos(target_angles), np.sin(target_angles)])
        vertices = np.vstack([source_arc, [0, 0], target_arc, [0, 0], source_arc[0], source_arc[0]])
        codes = ([Path.MOVETO] + [Path.LINETO] * 17 + [Path.CURVE3, Path.CURVE3]
                 + [Path.LINETO] * 17 + [Path.CURVE3, Path.CURVE3, Path.CLOSEPOLY])
        axis.add_patch(PathPatch(Path(vertices, codes), facecolor=colors[source],
                                 edgecolor="none", alpha=0.48))
        if directed:
            midpoint = (end + finish) / 2
            unit = np.array([np.cos(midpoint), np.sin(midpoint)])
            axis.add_patch(FancyArrowPatch(0.79 * unit, 0.99 * unit, arrowstyle="-|>",
                                           mutation_scale=8, lw=0.85,
                                           color=colors[source], zorder=3))
    for start, total, color, label in zip(starts, totals, colors, labels):
        stop = start + total * extent
        axis.add_patch(Wedge((0, 0), 1.06, *np.rad2deg([start, stop]),
                             width=0.06, facecolor=color, edgecolor="white"))
        midpoint = (start + stop) / 2
        axis.text(1.17 * np.cos(midpoint), 1.17 * np.sin(midpoint), label,
                  ha="center", va="center", fontsize=9)
    axis.set(xlim=(-1.32, 1.32), ylim=(-1.32, 1.32), aspect="equal")
    axis.set_axis_off()
    return axis


def polygon_area(vertices: NDArray) -> float:
    """Return unsigned planar area. vertices contains an ordered polygon boundary."""
    if len(vertices) < 3:
        return 0.0
    x_coordinates, y_coordinates = np.asarray(vertices).T
    return float(0.5 * abs(x_coordinates @ np.roll(y_coordinates, -1)
                           - y_coordinates @ np.roll(x_coordinates, -1)))


def _clip_half_plane(vertices: NDArray, normal: NDArray, limit: float) -> NDArray:
    """Clip polygon vertices to normal • point <= limit, the power-cell bisector."""
    if len(vertices) == 0:
        return vertices
    clipped = []
    distances = vertices @ normal - limit
    for previous, current, previous_distance, current_distance in zip(
        np.roll(vertices, 1, axis=0), vertices, np.roll(distances, 1), distances
    ):
        inside_before = previous_distance <= 0
        inside = current_distance <= 0
        if inside_before != inside:
            fraction = previous_distance / (previous_distance - current_distance)
            clipped.append(previous + fraction * (current - previous))
        if inside:
            clipped.append(current)
    return np.asarray(clipped, dtype=float).reshape(-1, 2)


def _power_cells(boundary: NDArray, sites: NDArray, weights: NDArray) -> list[NDArray]:
    """Return clipped cells inside boundary, one per site in sites and its power weight."""
    cells = []
    square_norms = (sites**2).sum(axis=1)
    for site in range(len(sites)):
        cell = boundary
        for other in range(len(sites)):
            if site != other:
                normal = 2 * (sites[other] - sites[site])
                limit = square_norms[other] - square_norms[site] + weights[site] - weights[other]
                cell = _clip_half_plane(cell, normal, limit)
        cells.append(cell)
    return cells


def _area_error(
    free_weights: NDArray, boundary: NDArray, sites: NDArray, targets: NDArray,
) -> NDArray:
    """Residual for free_weights, with final weight fixed to zero. boundary clips sites; targets gives their areas."""
    cells = _power_cells(boundary, sites, np.r_[free_weights, 0.0])
    actual = np.array([polygon_area(cell) for cell in cells])
    return (actual - targets) / targets


def weighted_voronoi_cells(
    boundary: NDArray,
    weights: Sequence[float],
    rng: np.random.Generator,
    *,
    relative_area_tolerance: float = 0.01,
) -> list[NDArray]:
    """Partition convex boundary into cells proportional to weights.

    boundary is an ordered convex polygon; weights are finite positive sibling values.
    rng chooses reproducible interior sites. relative_area_tolerance bounds each
    absolute area error divided by its target area.
    """
    boundary = np.asarray(boundary, dtype=float)
    weights = np.asarray(weights, dtype=float)
    if (boundary.ndim != 2 or boundary.shape[1] != 2 or len(boundary) < 3
            or not np.isfinite(boundary).all() or weights.ndim != 1 or weights.size == 0
            or not np.isfinite(weights).all() or (weights <= 0).any()
            or not 0 < relative_area_tolerance < 1):
        raise ValueError("Supply an ordered convex boundary and positive finite weights.")
    origin = boundary.mean(axis=0)
    scale = np.ptp(boundary, axis=0).max()
    if scale <= 0:
        raise ValueError("The boundary must have positive area.")
    normalized = (boundary - origin) / scale
    area = polygon_area(normalized)
    if area <= 0:
        raise ValueError("The boundary must have positive area.")
    if len(weights) == 1:
        return [boundary.copy()]
    targets = area * weights / weights.sum()
    for _ in range(3):
        # Place each site strictly inside the convex boundary by mixing vertices.
        # 对凸多边形顶点加权，使各生成点严格位于边界内。
        mixture = rng.dirichlet(np.full(len(boundary), 0.20), size=len(weights))
        sites = mixture @ normalized
        fit = least_squares(_area_error, np.zeros(len(weights) - 1),
                            args=(normalized, sites, targets), max_nfev=240)
        if np.max(np.abs(fit.fun)) <= relative_area_tolerance:
            cells = _power_cells(normalized, sites, np.r_[fit.x, 0.0])
            return [cell * scale + origin for cell in cells]
    raise RuntimeError("The cells did not meet the requested relative area tolerance.")
