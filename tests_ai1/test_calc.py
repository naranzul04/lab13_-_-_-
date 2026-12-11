"""AI 1 (Cursor, Grok 4.7, 2026-12-11).

Спецификаци нь calc.py-гийн docstring. 70/100 болон шалгалтын алдааны
замыг хамралтын давталт нэмсэн.
"""

import pytest

import calc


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


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 150])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([90], 4),
        ([80], 3),
        ([70], 2),
        ([60], 1),
        ([0], 0),
        ([100, 80, 70, 60, 50], 2),
    ],
)
def test_gpa_of_valid_scores(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_scholarship_with_violation_is_zero():
    assert calc.scholarship(3.9, 18, True) == 0


def test_scholarship_gpa_3_with_zero_credits_is_50():
    """Спек: gpa>=3.0 бол кредит 0 байсан ч 50. Эхний ноорог 0 гэж буруу хүлээсэн."""
    assert calc.scholarship(3.0, 0, False) == 50


def test_scholarship_below_3_is_zero():
    assert calc.scholarship(2.99, 20, False) == 0


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-0.01, 10), (4.01, 10), (3.0, -1)],
)
def test_scholarship_rejects_out_of_range(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 4, 6, 15, 50),
    ],
)
def test_total_score_valid_sum(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-0.01, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (0, -0.01, 0, 0, 0),
        (0, 0, -0.01, 0, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 0, -0.01, 0),
        (0, 0, 0, 10.01, 0),
    ],
)
def test_total_score_rejects_one_field_out_of_range(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(
    strict=True,
    reason="lab=41 спекийн 0-40 мужаас гадуур боловч ValueError өгөхгүй",
)
def test_total_score_lab_41_raises():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 15, 100),
        (4.0, 18, 100),
        (3.8, 14, 70),
        (3.4, 12, 70),
        (3.4, 11, 50),
    ],
)
def test_scholarship_upper_tiers(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("exam", [-0.01, 30.01, 31])
def test_total_score_rejects_exam_out_of_range(exam):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, 5, exam)
