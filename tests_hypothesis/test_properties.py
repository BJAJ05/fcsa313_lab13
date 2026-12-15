from hypothesis import example, given, strategies as st
import pytest

import calc

SPEC = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}

scores = st.floats(min_value=0, max_value=100, allow_nan=False)
invalid_scores = (st.floats(max_value=0, exclude_max=True, allow_nan=False)
                  | st.floats(min_value=100, exclude_min=True, allow_nan=False))
gpas = st.floats(min_value=0, max_value=4, allow_nan=False)
credits = st.integers(min_value=0, max_value=200)


def valid(field):
    lo, hi = SPEC[field]
    return st.integers(lo, hi)


def invalid(field):
    lo, hi = SPEC[field]
    return st.integers(lo - 100, lo - 1) | st.integers(hi + 1, hi + 100)


@given(score=scores)
def test_letter_grade_output_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=invalid_scores)
def test_letter_grade_error_contract(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(values=st.lists(scores, min_size=1))
def test_gpa_range(values):
    assert 0 <= calc.gpa(values) <= 4


@given(values=st.just([]) | st.builds(lambda xs, bad: xs + [bad], st.lists(scores), invalid_scores))
def test_gpa_error_contract(values):
    with pytest.raises(ValueError):
        calc.gpa(values)


@given(x=scores, n=st.integers(min_value=1, max_value=50), values=st.lists(scores, min_size=1))
def test_gpa_metamorphic(x, n, values):
    assert calc.gpa([x] * n) == calc.gpa([x])
    assert calc.gpa(values[::-1]) == calc.gpa(values)


@given(g1=gpas, g2=gpas, cr=credits)
def test_scholarship_monotonic_in_gpa(g1, g2, cr):
    lo, hi = sorted((g1, g2))
    assert calc.scholarship(lo, cr, False) <= calc.scholarship(hi, cr, False)


@given(g=gpas, cr=credits, violation=st.booleans())
def test_scholarship_violation_and_output_set(g, cr, violation):
    result = calc.scholarship(g, cr, violation)
    assert result in {0, 50, 70, 100}
    if violation:
        assert result == 0


@given(
    args=st.one_of(
        st.tuples(st.floats(max_value=0, exclude_max=True, allow_nan=False), credits),
        st.tuples(st.floats(min_value=4, exclude_min=True, allow_nan=False), credits),
        st.tuples(gpas, st.integers(max_value=-1)),
    ),
    violation=st.booleans(),
)
def test_scholarship_error_contract(args, violation):
    with pytest.raises(ValueError):
        calc.scholarship(*args, violation)


@given(att=valid("att"), lab=valid("lab"), quiz1=valid("quiz1"), quiz2=valid("quiz2"), exam=valid("exam"))
def test_total_score_range_and_sum(att, lab, quiz1, quiz2, exam):
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert total == att + lab + quiz1 + quiz2 + exam
    assert 0 <= total <= 100


@given(att=invalid("att"), lab=valid("lab"), quiz1=valid("quiz1"), quiz2=valid("quiz2"), exam=valid("exam"))
def test_total_score_error_contract_att(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(strict=True, reason="calc.py лабын дээд заагийг 50 гэж шалгадаг (спек 40): lab=41 үед ValueError өгөхгүй")
@given(att=valid("att"), lab=invalid("lab"), quiz1=valid("quiz1"), quiz2=valid("quiz2"), exam=valid("exam"))
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)
def test_total_score_error_contract_lab(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=valid("att"), lab=st.integers(-100, -1), quiz1=valid("quiz1"), quiz2=valid("quiz2"), exam=valid("exam"))
def test_total_score_error_contract_lab_below_zero(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=valid("att"), lab=valid("lab"), quiz1=invalid("quiz1"), quiz2=valid("quiz2"), exam=valid("exam"))
def test_total_score_error_contract_quiz1(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=valid("att"), lab=valid("lab"), quiz1=valid("quiz1"), quiz2=invalid("quiz2"), exam=valid("exam"))
def test_total_score_error_contract_quiz2(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=valid("att"), lab=valid("lab"), quiz1=valid("quiz1"), quiz2=valid("quiz2"), exam=invalid("exam"))
def test_total_score_error_contract_exam(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
