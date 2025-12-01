from pathlib import Path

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
    )
    chart.show_x_axis = False
    chart.show_y_axis = False
    chart.legend_at_bottom = True
    chart.legend_at_bottom_columns = 1
    name = instance_name or (output_path.stem if output_path else "solution")
    chart.title = f"Utilidor network: {name}"

    if validation:
        status = "valid" if validation["valid"] else "invalid"
        chart.subtitle = (
            f"{status} | claimed cost {solution['cost']:.3f}, recomputed {validation['computed_cost']:.3f}"
        )
    else:
        chart.subtitle = f"cost: {solution['cost']:.3f}"

    coords = problem["sources"].tolist() + problem["sinks"].tolist()

    edge_series = []
    for u, v in solution["edges"]:
        edge_series.append({"value": (coords[u][0], coords[u][1]), "label": f"{u}-{v}"})
        edge_series.append({"value": (coords[v][0], coords[v][1]), "label": f"{u}-{v}"})
        edge_series.append(None)  # break line between edges
    if edge_series:
        chart.add("Edges", edge_series, stroke=True, show_dots=False)

    chart.add(
        "Sources",
        [{"value": (float(x), float(y)), "label": f"S{i}"} for i, (x, y) in enumerate(problem["sources"])],
        stroke=False,
        show_dots=True,
        dots_size=16,
    )
    chart.add(
        "Sinks",
        [
            {"value": (float(x), float(y)), "label": f"T{i}"}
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
