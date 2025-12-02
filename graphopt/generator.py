import numpy as np


def generate_points(count, x_range, y_range, rng):
    xs = rng.uniform(x_range[0], x_range[1], size=count)
    ys = rng.uniform(y_range[0], y_range[1], size=count)
    return np.stack([xs, ys], axis=1)


def generate_problem(
    num_sources,
    num_sinks,
    x_range=(-1.0, 1.0),
    y_range=(-1.0, 1.0),
    seed=None,
    distribution="uniform",
):
    """
    Generate a random problem with the given number of sources and sinks.

    Currently supports uniform distribution; structured to allow other distributions later.
    """
    rng = np.random.default_rng(seed)
    if distribution != "uniform":
        raise ValueError(f"Unsupported distribution '{distribution}'")

    sources = generate_points(num_sources, x_range, y_range, rng)
    sinks = generate_points(num_sinks, x_range, y_range, rng)
    return {"sources": sources, "sinks": sinks}
