"""Хэсэг B — Hypothesis шинж чанарууд. calc.py-г өөрчлөхгүй."""

import pytest
from hypothesis import example, given, strategies as st

import calc

_GRADES = {"A", "B", "C", "D", "F"}
_GRADE_RANK = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
_SCHOLARSHIP = {0, 50, 70, 100}

_finite = dict(allow_nan=False, allow_infinity=False)


def _between(low, high):
    return st.floats(min_value=low, max_value=high, **_finite)


def _outside(low, high, span=100):
    """Спекийн мужийн доод ба дээд тал, хоёуланг нь."""
    return st.one_of(
        st.floats(min_value=low - span, max_value=low, exclude_max=True, **_finite),
        st.floats(min_value=high, max_value=high + span, exclude_min=True, **_finite),
    )


_att = _between(0, 10)
_lab = _between(0, 40)
_quiz = _between(0, 10)
_exam = _between(0, 30)
_score = _between(0, 100)
_gpa = _between(0, 4)
_credits = st.integers(min_value=0, max_value=40)


@given(score=_score)
def test_letter_grade_in_valid_set(score):
    """Гаралтын олонлог: хүчинтэй оноо зөвхөн A–F."""
    assert calc.letter_grade(score) in _GRADES


@given(score=_outside(0, 100))
def test_letter_grade_rejects_out_of_range(score):
    """Алдааны гэрээ: 0–100-аас гадуур ValueError."""
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(low=_score, high=_score)
def test_letter_grade_monotonic(low, high):
    """Монотон: өндөр оноо доогуур үсэг авахгүй."""
    if low > high:
        low, high = high, low
    assert _GRADE_RANK[calc.letter_grade(low)] <= _GRADE_RANK[calc.letter_grade(high)]


@given(scores=st.lists(_score, min_size=1, max_size=8))
def test_gpa_stays_inside_zero_to_four(scores):
    """Муж/инвариант: хүчинтэй дүнгийн голч 0–4."""
    result = calc.gpa(scores)
    assert 0 <= result <= 4


@given(scores=st.lists(_score, max_size=0))
def test_gpa_empty_raises(scores):
    """Алдааны гэрээ: хоосон жагсаалт ValueError."""
    with pytest.raises(ValueError):
        calc.gpa(scores)


@given(gpa_val=_gpa, credits=_credits, has_violation=st.booleans())
def test_scholarship_in_valid_set(gpa_val, credits, has_violation):
    """Гаралтын олонлог: тэтгэлэг зөвхөн 0, 50, 70, 100."""
    assert calc.scholarship(gpa_val, credits, has_violation) in _SCHOLARSHIP


@given(gpa_val=_gpa, credits=_credits)
def test_violation_forces_zero(gpa_val, credits):
    """Метаморф: сахилгын зөрчил нэмэхэд тэтгэлэг 0 болно."""
    assert calc.scholarship(gpa_val, credits, True) == 0


@given(low=_gpa, high=_gpa, credits=_credits)
def test_scholarship_monotonic_in_gpa(low, high, credits):
    """Монотон: голч өсвөл тэтгэлэг буурахгүй."""
    if low > high:
        low, high = high, low
    without = calc.scholarship
    assert without(low, credits, False) <= without(high, credits, False)


@given(gpa_val=_outside(0, 4), credits=_credits, has_violation=st.booleans())
def test_scholarship_rejects_gpa_out_of_range(gpa_val, credits, has_violation):
    """Алдааны гэрээ: голч 0–4-өөс гадуур ValueError."""
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@given(gpa_val=_gpa, credits=st.integers(min_value=-50, max_value=-1), has_violation=st.booleans())
def test_scholarship_rejects_negative_credits(gpa_val, credits, has_violation):
    """Алдааны гэрээ: сөрөг кредит ValueError."""
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@given(att=_att, lab=_lab, quiz1=_quiz, quiz2=_quiz, exam=_exam)
def test_total_score_equals_sum_within_range(att, lab, quiz1, quiz2, exam):
    """Муж/инвариант: хүчинтэй задаргааны нийлбэр өөртэйгөө тэнцүү, 0–100 дотор."""
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == pytest.approx(att + lab + quiz1 + quiz2 + exam)
    assert 0 <= result <= 100


@given(att=_att, lab=_lab, quiz1=_quiz, quiz2=_quiz, exam=_exam)
def test_quiz_order_does_not_change_total(att, lab, quiz1, quiz2, exam):
    """Метаморф: сорил 1 ба сорил 2-ын байр солиход нийлбэр хэвээр."""
    forward = calc.total_score(att, lab, quiz1, quiz2, exam)
    swapped = calc.total_score(att, lab, quiz2, quiz1, exam)
    assert forward == pytest.approx(swapped)


@given(att=_outside(0, 10), lab=_lab, quiz1=_quiz, quiz2=_quiz, exam=_exam)
def test_total_score_rejects_bad_attendance(att, lab, quiz1, quiz2, exam):
    """Алдааны гэрээ: зөвхөн ирц мужаас гадуур."""
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(
    strict=True,
    reason="lab=41 спекийн 0-40 мужаас гадуур боловч ValueError өгөхгүй",
)
@given(att=_att, lab=_outside(0, 40), quiz1=_quiz, quiz2=_quiz, exam=_exam)
@example(att=0.0, lab=41.0, quiz1=0.0, quiz2=0.0, exam=0.0)
def test_total_score_rejects_bad_lab(att, lab, quiz1, quiz2, exam):
    """Алдааны гэрээ: зөвхөн лаб мужаас гадуур (доод ба дээд)."""
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=_att, lab=_lab, quiz1=_outside(0, 10), quiz2=_quiz, exam=_exam)
def test_total_score_rejects_bad_quiz1(att, lab, quiz1, quiz2, exam):
    """Алдааны гэрээ: зөвхөн сорил 1 мужаас гадуур."""
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=_att, lab=_lab, quiz1=_quiz, quiz2=_outside(0, 10), exam=_exam)
def test_total_score_rejects_bad_quiz2(att, lab, quiz1, quiz2, exam):
    """Алдааны гэрээ: зөвхөн сорил 2 мужаас гадуур."""
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=_att, lab=_lab, quiz1=_quiz, quiz2=_quiz, exam=_outside(0, 30))
def test_total_score_rejects_bad_exam(att, lab, quiz1, quiz2, exam):
    """Алдааны гэрээ: зөвхөн шалгалт мужаас гадуур."""
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
