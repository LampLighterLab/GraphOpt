from pathlib import Path

import numpy as np
import pygal
from pygal.style import Style


def render_pygal(
    problem,
    solution,
    output_path=None,
    *,
    instance_name=None,
    validation=None,
    display=False,
    save=False,
):
    """Render a solution with pygal and save it to an SVG file."""
    style = Style(
        background="transparent",
        plot_background="transparent",
        legend_box_border_color="transparent",
        dots_size=14,
    )
    chart = pygal.XY(
        show_legend=True,
        stroke=False,
        height=400,
        show_x_guides=False,
        show_y_guides=False,
        show_x_labels=False,
        show_y_labels=False,
        style=style,
        allow_interruptions=True,
        aspect_ratio=1,
    )
    chart.show_x_axis = False
    chart.show_y_axis = False
    chart.legend_at_bottom = True
    chart.legend_at_bottom_columns = 1
    name = instance_name or (output_path.stem if output_path else "solution")
    chart.title = f"Utilidor network: {name} | cost {solution['cost']:.3f}"

    if validation:
        status = "valid" if validation["valid"] else "invalid"
        chart.subtitle = f"{status} | claimed cost {solution['cost']:.3f}, recomputed {validation['computed_cost']:.3f}"

    coords = problem["sources"].tolist() + problem["sinks"].tolist()

    # enforce equal scaling on axes
    coords_arr = np.array(coords, dtype=float)
    xmin, ymin = coords_arr.min(axis=0)
    xmax, ymax = coords_arr.max(axis=0)
    span = max(xmax - xmin, ymax - ymin)
    if span == 0:
        span = 1.0
    pad = 0.05 * span
    cx = 0.5 * (xmin + xmax)
    cy = 0.5 * (ymin + ymax)
    chart.xrange = (cx - 0.5 * span - pad, cx + 0.5 * span + pad)
    chart.yrange = (cy - 0.5 * span - pad, cy + 0.5 * span + pad)

    normalized_edges = [tuple(sorted((u, v))) for u, v in solution["edges"]]
    if normalized_edges:
        edge_series = []
        for u, v in sorted(normalized_edges):
            edge_series.append(
                {"value": (coords[u][0], coords[u][1]), "label": f"{u}-{v}"}
            )
            edge_series.append(
                {"value": (coords[v][0], coords[v][1]), "label": f"{u}-{v}"}
            )
            edge_series.append(None)  # break line between edges
        chart.add("Edges", edge_series, stroke=True, show_dots=False)

    chart.add(
        "Sources",
        [
            {
                "value": (float(x), float(y)),
                "label": f"S{i} (node {i})",
                "tooltip": f"S{i} (node {i})",
                "label_font_size": 12,
                "value_font_size": 12,
            }
            for i, (x, y) in enumerate(problem["sources"])
        ],
        stroke=False,
        show_dots=True,
        dots_size=16,
    )
    chart.add(
        "Sinks",
        [
            {
                "value": (float(x), float(y)),
                "label": f"T{i} (node {i})",
                "tooltip": f"T{i} (node {i})",
                "label_font_size": 12,
                "value_font_size": 12,
            }
            for i, (x, y) in enumerate(problem["sinks"], start=len(problem["sources"]))
        ],
        stroke=False,
        show_dots=True,
        dots_size=16,
    )

    if display:
        chart.render_in_browser()
    if save and output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        chart.render_to_file(str(output_path))
        return output_path
    return None
