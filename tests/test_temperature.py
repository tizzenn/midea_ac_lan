"""Unit tests for device temperature-step rounding."""

import unittest
from pathlib import Path
from runpy import run_path

round_temperature_to_step = run_path(
    str(Path(__file__).parents[1] / "custom_components/midea_ac_lan/temperature.py"),
)["round_temperature_to_step"]

WHOLE_DEGREE_LOW = 22
WHOLE_DEGREE_HIGH = 23
HALF_DEGREE_LOW = 22
HALF_DEGREE_HIGH = 22.5
FALLBACK_TARGET = 22.5


class TestRoundTemperatureToStep(unittest.TestCase):
    """Verify negotiated increments and safe fallback behavior."""

    @staticmethod
    def test_whole_degree_device() -> None:
        """Round whole-degree device targets to whole degrees."""
        assert round_temperature_to_step(22.4, 1) == WHOLE_DEGREE_LOW
        assert round_temperature_to_step(22.5, 1) == WHOLE_DEGREE_HIGH

    @staticmethod
    def test_half_degree_device() -> None:
        """Round half-degree device targets to half degrees."""
        assert round_temperature_to_step(22.2, 0.5) == HALF_DEGREE_LOW
        assert round_temperature_to_step(22.3, 0.5) == HALF_DEGREE_HIGH

    @staticmethod
    def test_missing_or_invalid_step_uses_half_degree() -> None:
        """Use the compatibility fallback for invalid device increments."""
        for step in (None, True, False, 0, -1, float("nan"), float("inf"), "1"):
            assert round_temperature_to_step(22.3, step) == FALLBACK_TARGET

    @staticmethod
    def test_other_device_family_compatibility_fallback() -> None:
        """Preserve half-degree behavior for families without temperature_step."""
        # CC/CF devices in midea-local 6.2.0 do not expose temperature_step.
        step = getattr(object(), "temperature_step", 0.5)
        assert round_temperature_to_step(22.3, step) == FALLBACK_TARGET


if __name__ == "__main__":
    unittest.main()
