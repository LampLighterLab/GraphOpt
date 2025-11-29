from __future__ import annotations

from pathlib import Path
from typing import Optional

import pygal
from pygal.style import Style

from .models import Problem, Solution, ValidationResult


def render_pygal(
    problem: Problem,
    solution: Solution,
    output_path: Path,
    *,
    instance_name: Optional[str] = None,
    validation: Optional[ValidationResult] = None,
) -> Path:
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
    )
    chart.show_x_axis = False
    chart.show_y_axis = False
    chart.legend_at_bottom = True
    chart.legend_at_bottom_columns = 1
    name = instance_name or output_path.stem
    chart.title = f"Utilidor network: {name}"

    if validation:
        status = "valid" if validation.valid else "invalid"
        chart.subtitle = f"{status} | claimed cost {solution.cost:.3f}, recomputed {validation.computed_cost:.3f}"

    coords = problem.node_coordinates

    edge_series = []
    for u, v in solution.edges:
        edge_series.append(
            {"value": (coords[u - 1][0], coords[u - 1][1]), "label": f"{u}-{v}"}
        )
        edge_series.append(
            {"value": (coords[v - 1][0], coords[v - 1][1]), "label": f"{u}-{v}"}
        )
        edge_series.append(None)  # break line between edges
    if edge_series:
        chart.add("Edges", edge_series, stroke=True, show_dots=False)

    chart.add(
        "Sources",
        [
            {"value": (float(x), float(y)), "label": f"S{i + 1}"}
            for i, (x, y) in enumerate(problem.sources)
        ],
        stroke=False,
        show_dots=True,
        dots_size=16,
    )
    chart.add(
        "Sinks",
        [
            {"value": (float(x), float(y)), "label": f"T{i}"}
            for i, (x, y) in enumerate(problem.sinks, start=problem.num_sources + 1)
        ],
        stroke=False,
        show_dots=True,
        dots_size=16,
    )

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    chart.render_to_file(str(output_path))
    return output_path
