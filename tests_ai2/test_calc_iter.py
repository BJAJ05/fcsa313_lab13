
    
  
"""Mutation-oriented tests for calc.py.

These tests complement test_calc.py: they focus on values immediately beside
numeric boundaries, fractional arithmetic, duplicate weighting, and validation
precedence rather than repeating the original examples.
"""

import math

import pytest

import calc


# Values very close to each grade cutoff can expose small constant changes that
# the coarser hundredth-point examples in test_calc.py may not detect.
@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (59.999999999, "F"),
        (60.000000001, "D"),
        (69.999999999, "D"),
        (70.000000001, "C"),
        (79.999999999, "C"),
        (80.000000001, "B"),
        (89.999999999, "B"),
        (90.000000001, "A"),
    ],
)
def test_letter_grade_respects_cutoffs_at_finer_precision(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [
        math.nextafter(0.0, -math.inf),
        math.nextafter(100.0, math.inf),
    ],
)
def test_letter_grade_rejects_adjacent_floats_outside_domain(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_counts_repeated_courses_with_their_full_weight():
    # A duplicate must contribute twice to both the total and the divisor.
    assert calc.gpa([100, 100, 80, 0]) == pytest.approx(2.75)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8000000001, 15, 100),
        (3.7999999999, 15, 70),
        (3.4, 14.9999999999, 70),
        (3.4, 15.0000000001, 70),
        (3.4000000001, 12, 70),
        (3.3999999999, 12, 50),
        (3.4, 11.9999999999, 50),
        (3.4, 12.0000000001, 70),
        (3.0000000001, 0, 50),
        (2.9999999999, 30, 0),
    ],
)
def test_scholarship_thresholds_are_not_rounded(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (math.nextafter(0.0, -math.inf), 15),
        (math.nextafter(4.0, math.inf), 15),
        (3.5, math.nextafter(0.0, -math.inf)),
    ],
)
def test_scholarship_rejects_values_immediately_outside_input_domain(
    gpa_val, credits
):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.1, 15),
        (4.1, 15),
        (3.5, -0.1),
    ],
)
def test_scholarship_validates_inputs_before_applying_violation_override(
    gpa_val, credits
):
    # A violation overrides an otherwise valid award, not invalid arguments.
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, True)


def test_total_score_preserves_fractional_points_in_every_component():
    components = (1.25, 12.5, 2.75, 6.25, 18.5)
    assert calc.total_score(*components) == pytest.approx(41.25)


@pytest.mark.parametrize(
    ("component_index", "boundary", "toward"),
    [
        (0, 0.0, -math.inf),
        (0, 10.0, math.inf),
        (1, 0.0, -math.inf),
        (2, 0.0, -math.inf),
        (2, 10.0, math.inf),
        (3, 0.0, -math.inf),
        (3, 10.0, math.inf),
        (4, 0.0, -math.inf),
        (4, 30.0, math.inf),
    ],
)
def test_total_score_rejects_the_float_immediately_outside_each_component_range(
    component_index, boundary, toward
):
    components = [0.0] * 5
    components[component_index] = math.nextafter(boundary, toward)

    with pytest.raises(ValueError):
        calc.total_score(*components)

