"""Temperature conversion helpers for Midea climate entities."""

from math import floor, isfinite


def round_temperature_to_step(temperature: float, temperature_step: object) -> float:
    """Round a target temperature to the device's supported increment.

    Returns:
        The rounded target temperature in degrees Celsius.

    """
    if (
        isinstance(temperature_step, bool)
        or not isinstance(temperature_step, (int, float))
        or not isfinite(temperature_step)
        or temperature_step <= 0
    ):
        temperature_step = 0.5

    return round(
        floor((temperature / temperature_step) + 0.5) * temperature_step,
        2,
    )
