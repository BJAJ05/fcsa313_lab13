#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_33 = calc_.gpa(scores=[False])
    assert var_33 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_70 = 3.0
    var_71 = calc_.total_score(att=True, lab=3.8, quiz1=3.8, quiz2=var_70, exam=False)
    assert var_71 == pytest.approx(11.6, abs=0.01, rel=0.01)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"GY\xc9")


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"S[\xe7\x15a")


def test_4():
    var_5 = calc_.scholarship(gpa_val=4, credits=475.21, has_violation=True)
    assert var_5 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_5)


def test_5():
    var_5 = calc_.scholarship(gpa_val=4, credits=475.21, has_violation=True)
    assert var_5 == 0


def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1416.22,
            lab=50,
            quiz1=(),
            quiz2=complex(-1151.88, -745.491921),
            exam={"Дүнгүй голч бодох боломжгүй": "9TNuK@b"},
        )


def test_7():
    var_70 = 3.0
    var_79 = calc_.scholarship(gpa_val=var_70, credits=var_70, has_violation=None)
    assert var_79 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_79, credits=var_79, has_violation=var_79)


def test_8():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1733)


def test_9():
    var_70 = 4.0
    var_83 = calc_.scholarship(gpa_val=var_70, credits=var_70, has_violation=None)
    assert var_83 == 50
    var_96 = calc_.total_score(att=True, lab=3.8, quiz1=3.8, quiz2=var_70, exam=False)
    assert var_96 == pytest.approx(12.6, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_96, lab=var_83, quiz1=var_96, quiz2=(-422, False, True), exam=None
        )


def test_10():
    var_27 = calc_.letter_grade(score=False)
    assert var_27 == "F"
    var_34 = str
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1, credits=var_34, has_violation=var_34)


def test_11():
    var_5 = calc_.scholarship(gpa_val=4, credits=475.21, has_violation=True)
    assert var_5 == 0
    var_62 = calc_.scholarship(gpa_val=var_5, credits=True, has_violation=())
    assert var_62 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_62, credits=-1194.56, has_violation=None)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = calc_.gpa(scores=b"#E")
    assert var_0 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_1 = lambda *args, **kwargs: -447
    calc_.total_score(
        att=var_1, lab=var_0, quiz1={150.95, 679.49, 73}, quiz2=b"[\x0f", exam=var_0
    )


def test_13():
    var_5 = calc_.scholarship(gpa_val=4, credits=475.21, has_violation=True)
    assert var_5 == 0
    var_60 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_5, lab=var_5, quiz1=1813.45, quiz2=var_60, exam=var_60
        )


def test_14():
    var_5 = calc_.scholarship(gpa_val=4, credits=475.21, has_violation=True)
    assert var_5 == 0
    var_62 = calc_.scholarship(gpa_val=var_5, credits=True, has_violation=())
    assert var_62 == 0


def test_15():
    var_70 = 18.0
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=3.8, quiz1=3.8, quiz2=var_70, exam=False)


def test_16():
    var_70 = -4.0
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=3.8, quiz1=3.8, quiz2=var_70, exam=False)


def test_17():
    var_70 = 3.0
    var_74 = calc_.letter_grade
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_70,
            lab=var_70,
            quiz1=-2806,
            quiz2=b"\xc3\xf3d\xa7BN\xd5$\xb8",
            exam=var_74,
        )


def test_18():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=136, quiz1=[], quiz2=[], exam=("y9n", True, 2344)
        )


def test_19():
    var_67 = -4.603638609129498
    with pytest.raises(ValueError):
        calc_.total_score(
            att=2.99999999999999,
            lab=var_67,
            quiz1=complex(-2341.39388, -2200.7103),
            quiz2=lambda *args, **kwargs: 4858,
            exam=complex(-1684.0778879, -3862.1),
        )


def test_20():
    var_70 = 3.0
    var_79 = calc_.scholarship(gpa_val=var_70, credits=var_70, has_violation=None)
    assert var_79 == 50


def test_21():
    var_70 = 3.8
    var_83 = calc_.scholarship(gpa_val=var_70, credits=var_70, has_violation=None)
    assert var_83 == 50


def test_22():
    var_70 = 8.153161643857453
    var_119 = calc_.total_score(
        att=var_70, lab=var_70, quiz1=var_70, quiz2=False, exam=var_70
    )
    assert var_119 == pytest.approx(32.612646575429814, abs=0.01, rel=0.01)
    var_120 = calc_.scholarship(gpa_val=3.8, credits=var_119, has_violation=False)
    assert var_120 == 100


def test_23():
    var_70 = 4.0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_70, lab=var_70, quiz1=False, quiz2=var_70, exam=2273.91
        )


def test_24():
    var_70 = 4.0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_70, lab=var_70, quiz1=var_70, quiz2=var_70, exam=-961.52
        )
