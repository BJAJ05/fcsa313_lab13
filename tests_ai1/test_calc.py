"""
calc модулийн pytest тестүүд.

Бүх хүлээгдэж буй утгыг calc.py-ийн docstring дахь СПЕЦИФИКАЦИ (oracle)-аас
авсан, кодын одоогийн үйлдлээс биш. Тиймээс код спецификациас зөрвөл
тест унана. Энэ нь зорилготой: тест нь зөрүүг илрүүлэх ёстой.
"""
import itertools

import pytest

import calc


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        # Зааг утгууд: ангилал бүрийн доод ба дээд хил
        pytest.param(100, "A", id="A-max-100"),
        pytest.param(90, "A", id="A-lower-90"),
        pytest.param(89.99, "B", id="B-upper-89.99"),
        pytest.param(80, "B", id="B-lower-80"),
        pytest.param(79.99, "C", id="C-upper-79.99"),
        pytest.param(70, "C", id="C-lower-70"),
        pytest.param(69.99, "D", id="D-upper-69.99"),
        pytest.param(60, "D", id="D-lower-60"),
        pytest.param(59.99, "F", id="F-upper-59.99"),
        pytest.param(0, "F", id="F-min-0"),
        # Ангилал бүрийн дунд утга
        pytest.param(95, "A", id="A-mid"),
        pytest.param(85, "B", id="B-mid"),
        pytest.param(75, "C", id="C-mid"),
        pytest.param(65, "D", id="D-mid"),
        pytest.param(30, "F", id="F-mid"),
        # Бутархай утгууд
        pytest.param(90.0, "A", id="float-90.0"),
        pytest.param(0.01, "F", id="float-0.01"),
        pytest.param(99.99, "A", id="float-99.99"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [
        pytest.param(-0.01, id="just-below-0"),
        pytest.param(-1, id="minus-1"),
        pytest.param(-100, id="minus-100"),
        pytest.param(100.01, id="just-above-100"),
        pytest.param(101, id="101"),
        pytest.param(1000, id="1000"),
    ],
)
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        # Нэг дүн: үсэг бүрийн оноо (A=4, B=3, C=2, D=1, F=0)
        pytest.param([95], 4.0, id="single-A"),
        pytest.param([85], 3.0, id="single-B"),
        pytest.param([75], 2.0, id="single-C"),
        pytest.param([65], 1.0, id="single-D"),
        pytest.param([10], 0.0, id="single-F"),
        # Хэд хэдэн дүнгийн голч
        pytest.param([100, 0], 2.0, id="A-and-F"),
        pytest.param([90, 80, 70, 60, 50], 2.0, id="one-of-each"),
        pytest.param([90, 89.99], 3.5, id="A-B-boundary"),
        pytest.param([100, 100, 100], 4.0, id="all-max"),
        pytest.param([0, 59.99], 0.0, id="all-F"),
        pytest.param([90, 80, 80], 10 / 3, id="non-terminating-mean"),
        # list биш дараалал (tuple)
        pytest.param((95, 85), 3.5, id="tuple-input"),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores",
    [
        pytest.param([], id="empty-list"),
        pytest.param((), id="empty-tuple"),
    ],
)
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        pytest.param([-1], id="single-negative"),
        pytest.param([101], id="single-over-100"),
        pytest.param([95, 100.5], id="second-over-100"),
        pytest.param([80, -0.01, 70], id="middle-negative"),
    ],
)
def test_gpa_invalid_score_raises(scores):
    # Буруу оноо letter_grade-ээр дамжиж ValueError өгөх ёстой
    with pytest.raises(ValueError):
        calc.gpa(scores)


def test_gpa_does_not_mutate_input():
    scores = [95, 85, 75]
    calc.gpa(scores)
    assert scores == [95, 85, 75]


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        # 100 шат: gpa>=3.8 ба credits>=15
        pytest.param(4.0, 20, 100, id="100-max-gpa"),
        pytest.param(3.8, 15, 100, id="100-both-at-boundary"),
        # 100 шатны хилээс доош -> 70 шат руу унана
        pytest.param(3.8, 14, 70, id="credits-just-below-15"),
        pytest.param(3.79, 15, 70, id="gpa-just-below-3.8"),
        # 70 шат: gpa>=3.4 ба credits>=12
        pytest.param(3.4, 12, 70, id="70-both-at-boundary"),
        pytest.param(3.6, 13, 70, id="70-mid"),
        # 70 шатны хилээс доош -> 50 шат руу унана
        pytest.param(3.4, 11, 50, id="credits-just-below-12"),
        pytest.param(3.39, 12, 50, id="gpa-just-below-3.4"),
        pytest.param(3.39, 100, 50, id="many-credits-low-gpa"),
        # 50 шат: gpa>=3.0 (кредитээс үл хамаарна)
        pytest.param(3.0, 0, 50, id="50-boundary-zero-credits"),
        pytest.param(4.0, 0, 50, id="max-gpa-zero-credits"),
        # 0 шат
        pytest.param(2.99, 20, 0, id="gpa-just-below-3.0"),
        pytest.param(0.0, 0, 0, id="all-zero"),
        pytest.param(0, 30, 0, id="zero-gpa-many-credits"),
    ],
)
def test_scholarship_without_violation(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        pytest.param(4.0, 20, id="would-be-100"),
        pytest.param(3.8, 15, id="would-be-100-boundary"),
        pytest.param(3.4, 12, id="would-be-70"),
        pytest.param(3.0, 0, id="would-be-50"),
        pytest.param(0.0, 0, id="would-be-0"),
    ],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        pytest.param(-0.01, 15, id="gpa-just-below-0"),
        pytest.param(-1, 15, id="gpa-negative"),
        pytest.param(4.01, 15, id="gpa-just-above-4"),
        pytest.param(5, 20, id="gpa-5"),
        pytest.param(3.5, -1, id="credits-negative"),
        pytest.param(3.5, -0.5, id="credits-fraction-negative"),
        pytest.param(-1, -1, id="both-invalid"),
    ],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("scores", "credits", "expected"),
    [
        pytest.param([95, 92, 98], 15, 100, id="all-A-full-load"),
        pytest.param([95, 85], 12, 70, id="gpa-3.5"),
        pytest.param([85, 85], 20, 50, id="gpa-3.0"),
        pytest.param([75, 65], 20, 0, id="gpa-1.5"),
    ],
)
def test_gpa_feeds_into_scholarship(scores, credits, expected):
    # gpa() -> scholarship() гинжин хэрэглээ
    assert calc.scholarship(calc.gpa(scores), credits, False) == expected


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

# Спецификацийн дагуух дээд хязгаарууд
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}

LAB_BUG = pytest.mark.xfail(strict=True, reason="calc.py лабын дээд заагийг 50 гэж шалгадаг (спек 0-40)")


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        pytest.param(0, 0, 0, 0, 0, 0, id="all-min"),
        pytest.param(10, 40, 10, 10, 30, 100, id="all-max"),
        pytest.param(5, 20, 5, 5, 15, 50, id="all-half"),
        pytest.param(10, 0, 0, 0, 0, 10, id="only-att-max"),
        pytest.param(0, 40, 0, 0, 0, 40, id="only-lab-max"),
        pytest.param(0, 0, 10, 0, 0, 10, id="only-quiz1-max"),
        pytest.param(0, 0, 0, 10, 0, 10, id="only-quiz2-max"),
        pytest.param(0, 0, 0, 0, 30, 30, id="only-exam-max"),
        pytest.param(9.5, 35.5, 7.5, 8, 25.5, 86.0, id="fractional"),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        # Ирц 0-10
        ("att", -1), ("att", -0.01), ("att", 10.01), ("att", 11),
        # Лаб 0-40 (спецификаци!)
        ("lab", -1), ("lab", -0.01), pytest.param("lab", 40.01, marks=LAB_BUG), pytest.param("lab", 41, marks=LAB_BUG),
        pytest.param("lab", 50, marks=LAB_BUG),
        # Сорил тус бүр 0-10
        ("quiz1", -1), ("quiz1", -0.01), ("quiz1", 10.01), ("quiz1", 11),
        ("quiz2", -1), ("quiz2", -0.01), ("quiz2", 10.01), ("quiz2", 11),
        # Шалгалт 0-30
        ("exam", -1), ("exam", -0.01), ("exam", 30.01), ("exam", 31),
    ],
    ids=lambda v: str(v),
)
def test_total_score_component_out_of_range_raises(field, value):
    # Бусад бүрэлдэхүүнийг хүчинтэй дээд утгаар нь тогтоож, зөвхөн нэгийг нь эвдэнэ
    args = {**LIMITS, field: value}
    with pytest.raises(ValueError):
        calc.total_score(**args)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        pytest.param(*combo, marks=LAB_BUG if combo in {(10, 41, 10, 10, 30), (10, 50, 10, 10, 30)} else ())
        for combo in itertools.product(
            [0, 10, 11],          # att: min, max, хэтэрсэн
            [0, 40, 41, 50],      # lab: min, max, хэтэрсэн
            [0, 10],              # quiz1
            [0, 10],              # quiz2
            [0, 30, 31],          # exam: min, max, хэтэрсэн
        )
    ],
)
def test_total_score_result_always_within_0_100(att, lab, quiz1, quiz2, exam):
    # Спецификаци: "Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна."
    # Өөрөөр хэлбэл функц ValueError шидэх эсвэл 0-100 доторх утга буцаах ёстой.
    try:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100
