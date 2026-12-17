"""pytest finds files named test_*.py and runs each function whose name starts test_."""

import math

import pytest
from i_measures import gross_margin, percentage_change


def test_percentage_change_uses_the_prior_value_as_denominator():
    assert math.isclose(percentage_change(80_000, 92_000), 0.15)


def test_percentage_change_refuses_a_zero_prior():
    with pytest.raises(ValueError):
        percentage_change(0, 100)


def test_gross_margin_is_a_ratio_of_sums():
    # lines from Appendix G: margins 55.6%, 40.0%, 60.0%; their mean would be 51.9%
    assert math.isclose(gross_margin([90, 20, 40], [40, 12, 16]), 82 / 150)


def test_gross_margin_leaves_out_lines_with_no_cost():
    assert math.isclose(gross_margin([90, 20, 30], [40, 12, None]), 58 / 110)
