"""
test_calc_iter.py: 2-р давталт, мутац алах нэмэлт тестүүд.

test_calc.py нь мөр ба салааны 100% хамралттай. Гэхдээ хамралт нь зөвхөн
мөр бүр "ажилласан" эсэхийг хэмждэг, үр дүнг хэр нарийн шалгасныг хэмждэггүй.
Энэ файл test_calc.py-г давтахгүйгээр дараах аргуудаар мутантуудыг алахыг зорьсон:

  1. Бие даасан oracle-той тулгах нягт сүлжээ. Спецификацийг бүхэл тоон
     арифметикээр (оноо*100) дахин бичсэн. Тогтмол утгыг 1 эсвэл 0.01-ээр
     өөрчлөх, < <= > >= == != солих мутантуудыг алина.
  2. math.nextafter: хил бүрийн хамгийн ойрын float хөрш. Жишээ нь
     "credits >= 15" -> "credits > 14" мутант бүхэл тоон дээр ялгагдахгүй,
     харин 14.999... дээр ялгагдана.
  3. Метаморф шинж: дүнг k удаа давтах, бүрэлдэхүүнийг нэг нэгээр өсгөх.
     "/" -> "*", "-", "%" болон "+" -> "-" зэрэг арифметик мутантуудыг алина.
  4. Алдааны мессежийн яг утга. Тэмдэгт мөр солих ("XX...XX") болон
     ValueError(None) мутантуудыг алина. Мессежийг спецификацийн хэсэг гэж
     үзэхгүй бол эдгээр тестийг хасаж, тэдгээр мутантыг "спецификацийн
     хувьд эквивалент" гэж тэмдэглэж болно.

Хүлээгдэж буй утга бүр спецификациас гарсан. Иймд лабын дээд хязгаар (40)-ыг
шалгадаг test_total_score_accepts_exactly_spec_range[lab] тест одоогийн кодон
дээр унах ёстой, учир нь код лабыг 50 хүртэл зөвшөөрдөг.
"""
import math
from fractions import Fraction

import pytest

import calc


# ---------------------------------------------------------------------------
# Туслах функцууд ба спецификацийн бие даасан oracle
# ---------------------------------------------------------------------------

def _raises_value_error(func, *args, **kwargs):
    """func ValueError шидвэл True, утга буцаавал False."""
    try:
        func(*args, **kwargs)
    except ValueError:
        return True
    return False


def spec_letter(hundredths):
    """Спецификацийн үсгэн дүн. Оноог 100-аар үржүүлсэн бүхэл тоогоор авна
    (8999 == 89.99), иймээс float харьцуулалтаас хамаарахгүй."""
    if hundredths >= 9000:
        return "A"
    if hundredths >= 8000:
        return "B"
    if hundredths >= 7000:
        return "C"
    if hundredths >= 6000:
        return "D"
    return "F"


SPEC_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def spec_scholarship(gpa_hundredths, credits, has_violation):
    """Спецификацийн тэтгэлэг. gpa-г 100-аар үржүүлсэн бүхэл тоогоор авна."""
    if has_violation:
        return 0
    if gpa_hundredths >= 380 and credits >= 15:
        return 100
    if gpa_hundredths >= 340 and credits >= 12:
        return 70
    if gpa_hundredths >= 300:
        return 50
    return 0


NEXT_DOWN = lambda x: math.nextafter(x, -math.inf)  # noqa: E731
NEXT_UP = lambda x: math.nextafter(x, math.inf)  # noqa: E731


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

def test_letter_grade_matches_spec_on_every_hundredth():
    # 0.00, 0.01, ..., 100.00 буюу 10001 утга. h / 100 нь зөв дугуйлалттай
    # хуваалт тул 89.99 гэх мэт литералтай яг ижил float гарна.
    mismatches = []
    for h in range(0, 10001):
        score = h / 100
        got = calc.letter_grade(score)
        want = spec_letter(h)
        if got != want:
            mismatches.append((score, got, want))
    assert not mismatches, f"(оноо, авсан, хүлээсэн): {mismatches[:10]}"


def test_letter_grade_rejects_every_hundredth_just_outside_range():
    outside = [h / 100 for h in range(-200, 0)] + [h / 100 for h in range(10001, 10201)]
    accepted = [s for s in outside if not _raises_value_error(calc.letter_grade, s)]
    assert not accepted, f"ValueError шидээгүй утгууд: {accepted[:10]}"


@pytest.mark.parametrize(
    ("boundary", "at_or_above", "just_below"),
    [(90, "A", "B"), (80, "B", "C"), (70, "C", "D"), (60, "D", "F")],
    ids=["A|B", "B|C", "C|D", "D|F"],
)
def test_letter_grade_nearest_floats_around_boundary(boundary, at_or_above, just_below):
    assert calc.letter_grade(NEXT_DOWN(boundary)) == just_below
    assert calc.letter_grade(NEXT_UP(boundary)) == at_or_above


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        pytest.param(NEXT_UP(0.0), "F", id="smallest-positive"),
        pytest.param(NEXT_DOWN(100.0), "A", id="largest-below-100"),
    ],
)
def test_letter_grade_accepts_nearest_floats_inside_range(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [
        pytest.param(NEXT_DOWN(0.0), id="largest-negative"),
        pytest.param(NEXT_UP(100.0), id="smallest-above-100"),
    ],
)
def test_letter_grade_rejects_nearest_floats_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize("score", [-0.5, -250, 100.5, 250])
def test_letter_grade_error_message_contains_score(score):
    with pytest.raises(ValueError) as excinfo:
        calc.letter_grade(score)
    assert str(excinfo.value) == f"Оноо 0-100 хооронд байх ёстой: {score}"


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

GPA_SAMPLES = [
    pytest.param([95], id="one-A"),
    pytest.param([85, 72], id="B-C"),
    pytest.param([100, 0, 65], id="A-F-D"),
    pytest.param([50, 60, 70, 80, 90, 100], id="ascending"),
    pytest.param([59.99, 60, 89.99, 90], id="boundaries"),
]


def test_gpa_single_score_matches_spec_points_on_every_hundredth():
    # _POINTS толь бичгийн утга бүр (A=4 ... F=0) болон үсэг рүү хөрвүүлэлтийг шалгана
    mismatches = []
    for h in range(0, 10001):
        got = calc.gpa([h / 100])
        want = SPEC_POINTS[spec_letter(h)]
        if got != want:
            mismatches.append((h / 100, got, want))
    assert not mismatches, f"(оноо, авсан, хүлээсэн): {mismatches[:10]}"


@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_equals_exact_mean_of_spec_points(scores):
    # Fraction-оор бодсон яг голч. "/" -> "//" мутантыг алина (2.5 != 2)
    points = [SPEC_POINTS[spec_letter(round(s * 100))] for s in scores]
    expected = Fraction(sum(points), len(points))
    assert calc.gpa(scores) == pytest.approx(float(expected))


@pytest.mark.parametrize("k", [2, 3, 7])
@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_unchanged_when_every_score_repeated_k_times(scores, k):
    # Голч нь давтамжаас хамаарахгүй. "/" -> "*", "+", "-", "**", "%"
    # мутантуудад нийлбэр, урт хоёр өөр хурдаар өсөх тул үр дүн өөрчлөгдөнө.
    assert calc.gpa(scores * k) == pytest.approx(calc.gpa(scores))


def test_gpa_empty_error_message():
    with pytest.raises(ValueError) as excinfo:
        calc.gpa([])
    assert str(excinfo.value) == "Дүнгүй голч бодох боломжгүй"


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

def test_scholarship_matches_spec_on_full_grid():
    # gpa 0.00..4.00 (алхам 0.01) x credits 0..24 x зөрчил тийм/үгүй = 20050 тохиолдол
    mismatches = []
    for gpa_h in range(0, 401):
        gpa_val = gpa_h / 100
        for credits in range(0, 25):
            for violation in (False, True):
                got = calc.scholarship(gpa_val, credits, violation)
                want = spec_scholarship(gpa_h, credits, violation)
                if got != want:
                    mismatches.append((gpa_val, credits, violation, got, want))
    assert not mismatches, f"(gpa, credits, зөрчил, авсан, хүлээсэн): {mismatches[:10]}"


def test_scholarship_rejects_every_value_just_outside_range():
    accepted = []
    for h in list(range(-100, 0)) + list(range(401, 501)):
        if not _raises_value_error(calc.scholarship, h / 100, 15, False):
            accepted.append(("gpa", h / 100))
    for credits in list(range(-20, 0)) + [-0.5, -0.01]:
        if not _raises_value_error(calc.scholarship, 3.5, credits, False):
            accepted.append(("credits", credits))
    assert not accepted, f"ValueError шидээгүй: {accepted[:10]}"


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        pytest.param(NEXT_DOWN(3.8), 15, 70, id="gpa-just-under-3.8"),
        pytest.param(NEXT_DOWN(3.4), 12, 50, id="gpa-just-under-3.4"),
        pytest.param(NEXT_DOWN(3.0), 12, 0, id="gpa-just-under-3.0"),
        pytest.param(3.8, NEXT_DOWN(15.0), 70, id="credits-just-under-15"),
        pytest.param(3.4, NEXT_DOWN(12.0), 50, id="credits-just-under-12"),
        pytest.param(NEXT_DOWN(4.0), 15, 100, id="gpa-just-under-4"),
        pytest.param(NEXT_UP(0.0), 0, 0, id="gpa-smallest-positive"),
        pytest.param(3.0, NEXT_UP(0.0), 50, id="credits-smallest-positive"),
    ],
)
def test_scholarship_nearest_floats_around_thresholds(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        pytest.param(NEXT_UP(4.0), 15, id="gpa-just-over-4"),
        pytest.param(NEXT_DOWN(0.0), 15, id="gpa-just-under-0"),
        pytest.param(3.5, NEXT_DOWN(0.0), id="credits-just-under-0"),
    ],
)
def test_scholarship_rejects_nearest_floats_outside_range(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        pytest.param(-0.5, 10, id="gpa-negative"),
        pytest.param(4.5, 10, id="gpa-over-4"),
        pytest.param(3.0, -2, id="credits-negative"),
    ],
)
def test_scholarship_error_message(gpa_val, credits):
    with pytest.raises(ValueError) as excinfo:
        calc.scholarship(gpa_val, credits, False)
    assert str(excinfo.value) == "Буруу оролт"


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

# Спецификацийн дагуух дээд хязгаарууд
MAXES = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}

# Тэгээс ялгаатай, бүгд өөр өөр суурь утгууд. "+" -> "-" эсвэл операнд
# солигдох мутант нийлбэрийг заавал өөрчилнө. Нийлбэр нь 39.
BASE = {"att": 3, "lab": 17, "quiz1": 2, "quiz2": 6, "exam": 11}


def _half_steps(lo, hi):
    """lo-оос hi хүртэлх 0.5 алхамтай утгууд, хоёр төгсгөл орно."""
    return [k / 2 for k in range(2 * lo, 2 * hi + 1)]


@pytest.mark.parametrize("field", list(MAXES))
def test_total_score_each_component_adds_exactly_its_value(field):
    # Нэг бүрэлдэхүүнийг 0-оос дээд хязгаар хүртэл нэг нэгээр өсгөнө,
    # бусад нь BASE дээрээ тогтмол. Нийлбэр яг таарах ёстой.
    wrong = []
    for value in range(0, MAXES[field] + 1):
        args = {**BASE, field: value}
        total = calc.total_score(**args)
        if total != sum(args.values()):
            wrong.append((value, total, sum(args.values())))
    assert not wrong, f"{field}: (утга, авсан, хүлээсэн) {wrong}"


@pytest.mark.parametrize(
    "field",
    [
        pytest.param(f, marks=pytest.mark.xfail(strict=True, reason="calc.py лабын дээд заагийг 50 гэж шалгадаг (спек 0-40)"))
        if f == "lab" else f
        for f in MAXES
    ],
)
def test_total_score_accepts_exactly_spec_range(field):
    # -5-аас дээд хязгаарын 2 дахин хүртэл 0.5 алхмаар шалгана.
    # Спецификацийн муж дотор бол утга буцаах, гадна бол ValueError шидэх ёстой.
    wrong = []
    for value in _half_steps(-5, 2 * MAXES[field]):
        args = {**BASE, field: value}
        inside = 0 <= value <= MAXES[field]
        if _raises_value_error(calc.total_score, **args) == inside:
            wrong.append(value)
    assert not wrong, (
        f"{field} (спец 0-{MAXES[field]}): спецификацийн эсрэг хариу өгсөн утгууд {wrong}"
    )


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("att", -0.5, "Ирц 0-10 хооронд"),
        ("att", 10.5, "Ирц 0-10 хооронд"),
        ("lab", -0.5, "Лаб 0-40 хооронд"),
        # 50.5-ыг санаатай сонгосон: одоогийн код ч гэсэн энэ утгад алдаа шиднэ,
        # тиймээс энэ тест зөвхөн мессежийг шалгана, лабын хязгаарын алдааг биш.
        ("lab", 50.5, "Лаб 0-40 хооронд"),
        ("quiz1", -0.5, "Сорил 0-10 хооронд"),
        ("quiz1", 10.5, "Сорил 0-10 хооронд"),
        ("quiz2", -0.5, "Сорил 0-10 хооронд"),
        ("quiz2", 10.5, "Сорил 0-10 хооронд"),
        ("exam", -0.5, "Шалгалт 0-30 хооронд"),
        ("exam", 30.5, "Шалгалт 0-30 хооронд"),
    ],
    ids=lambda v: str(v),
)
def test_total_score_error_message_names_the_bad_component(field, value, message):
    args = {**BASE, field: value}
    with pytest.raises(ValueError) as excinfo:
        calc.total_score(**args)
    assert str(excinfo.value) == message
