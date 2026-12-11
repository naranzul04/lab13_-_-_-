#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_53 = calc_.letter_grade(score=100)
    assert var_53 == "A"


def test_1():
    var_3 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=False)
    assert var_3 == 50


def test_2():
    var_94 = calc_.gpa(scores={False})
    assert var_94 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_95 = calc_.total_score(
        att=var_94, lab=var_94, quiz1=var_94, quiz2=var_94, exam=var_94
    )
    assert var_95 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_3():
    var_3 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=False)
    assert var_3 == 50
    var_53 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_3, credits=var_53, has_violation=(True, 1, -1805))


def test_4():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_3)


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"(\x1b{y\xe4\x87\x0c\x8c\xd0")


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1aO\xa5v\xce\x1ds\xe67\x86\xc2\xe2\x87\xbb\xe7")


def test_7():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-730.57, credits=(), has_violation="FFCFДүнгүй голч бодох боломжгүй"
        )


def test_8():
    var_44 = bool
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3622,
            lab=var_44,
            quiz1=var_44,
            quiz2=var_44,
            exam=b"\xd6\xde\xf4\x84\xd3\xa8",
        )


def test_9():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-3160.64)


def test_10():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_39 = calc_.scholarship(gpa_val=var_3, credits=var_3, has_violation=var_3)
    assert var_39 == 0


def test_11():
    var_0 = object
    with pytest.raises(ValueError):
        calc_.total_score(att=-3046, lab=list, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2, credits=-1480.77, has_violation=True)


def test_13():
    var_40 = calc_.gpa(scores={False})
    assert var_40 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_43 = calc_.scholarship(gpa_val=var_40, credits=var_40, has_violation=-1180.9)
    assert var_43 == 0


def test_14():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_3, lab=-197.45, quiz1=var_3, quiz2=var_3, exam=None)


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"LW/B\x00\xb4@W\txG\xe1")


def test_16():
    var_40 = calc_.gpa(scores={False})
    assert var_40 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.letter_grade(score=var_40)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_40, lab=1518.03, quiz1="XPT%>", quiz2={"D": -2029.27}, exam=var_40
        )


def test_17():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_39 = calc_.scholarship(gpa_val=True, credits=var_3, has_violation=var_3)
    assert var_39 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_3, lab=var_3, quiz1=var_39, quiz2=-2386.74, exam=var_3
        )


def test_18():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_39 = calc_.scholarship(gpa_val=var_3, credits=var_3, has_violation=var_3)
    assert var_39 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_39,
            lab=var_3,
            quiz1=var_39,
            quiz2=4037.73,
            exam=b"\x14X\xc8R\xc1to\x11\xff\x9c\xef\xad\xf4}\x8c%\x90",
        )


def test_19():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_51 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_3, lab=var_3, quiz1=var_3, quiz2=var_51, exam=466)


def test_20():
    var_3 = calc_.gpa(scores=(26,))
    assert var_3 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_51 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_3,
            lab=False,
            quiz1=-2034.83,
            quiz2={"Дүнгүй голч бодох боломжгүй": var_51},
            exam=False,
        )


def test_21():
    var_3 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=False)
    assert var_3 == 50
    var_86 = calc_.letter_grade
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_3, quiz1=var_3, quiz2=(3220, False, False), exam=var_86
        )
