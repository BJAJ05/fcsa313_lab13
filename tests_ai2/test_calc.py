"""Tests for calc.py, based on the module's docstring specification."""

import pytest

import calc

LAB_BUG = pytest.mark.xfail(strict=True, reason="calc.py лабын дээд заагийг 50 гэж шалгадаг (спек 0-40)")


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01, -1, 101])
def test_letter_grade_rejects_scores_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([90], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([0], 0.0),
        ([100, 80, 70, 60, 0], 2.0),
        ([90, 89.99, 79.99, 59.99], 2.25),
    ],
)
def test_gpa_calculates_grade_point_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[-0.01], [100.01], [90, 101]])
def test_gpa_rejects_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # Highest scholarship tier: both thresholds are inclusive.
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        # Missing either highest-tier threshold falls through to 70%.
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        # Middle tier: both thresholds are inclusive.
        (3.4, 12, False, 70),
        (3.6, 13, False, 70),
        # Missing either middle-tier threshold falls through to 50% if GPA >= 3.0.
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        # Lowest positive tier depends only on GPA.
        (3.0, 0, False, 50),
        (3.39, 0, False, 50),
        # Below all GPA thresholds receives no scholarship.
        (2.99, 30, False, 0),
        (0.0, 0, False, 0),
        # A violation overrides otherwise qualifying results.
        (4.0, 20, True, 0),
        (3.5, 12, True, 0),
        (3.0, 0, True, 0),
    ],
)
def test_scholarship_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 15),
        (4.01, 15),
        (-1, 0),
        (3.5, -1),
    ],
)
def test_scholarship_rejects_out_of_range_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("parts", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
    ],
)
def test_total_score_valid_inputs_and_totals(parts, expected):
    result = calc.total_score(*parts)
    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("parts",),
    [
        ((-0.01, 0, 0, 0, 0),),
        ((10.01, 0, 0, 0, 0),),
        ((0, -0.01, 0, 0, 0),),
        # The specification says lab is limited to 0-40. These cases
        # intentionally detect the planted upper-bound bug in calc.py.
        pytest.param((0, 40.01, 0, 0, 0), marks=LAB_BUG),
        pytest.param((0, 50, 0, 0, 0), marks=LAB_BUG),
        ((0, 0, -0.01, 0, 0),),
        ((0, 0, 10.01, 0, 0),),
        ((0, 0, 0, -0.01, 0),),
        ((0, 0, 0, 10.01, 0),),
        ((0, 0, 0, 0, -0.01),),
        ((0, 0, 0, 0, 30.01),),
    ],
)
def test_total_score_rejects_out_of_range_components(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)
