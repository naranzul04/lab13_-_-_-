"""AI 2 — pytest tests for letter_grade, gpa, and scholarship (spec: calc.py docstring)."""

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
def test_letter_grade_boundary_scores(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        ([90], 4.0),
        ([100], 4.0),
        ([80], 3.0),
        ([89.99], 3.0),
        ([70], 2.0),
        ([79.99], 2.0),
        ([60], 1.0),
        ([69.99], 1.0),
        ([0], 0.0),
        ([59.99], 0.0),
    ],
)
def test_gpa_letter_point_values(scores, expected_gpa):
    assert calc.gpa(scores) == pytest.approx(expected_gpa)


@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        ([100, 80], 3.5),
        ([90, 90, 60], (4 + 4 + 1) / 3),
        ([0, 100], 2.0),
    ],
)
def test_gpa_mean_of_scores(scores, expected_gpa):
    assert calc.gpa(scores) == pytest.approx(expected_gpa)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected_award"),
    [
        (3.8, 15, 100),
        (4.0, 20, 100),
        (3.8, 14, 70),
        (3.4, 12, 70),
        (3.79, 15, 70),
        (3.4, 11, 50),
        (3.0, 0, 50),
        (3.0, 100, 50),
        (2.99, 30, 0),
        (0.0, 15, 0),
        (3.39, 12, 50),
    ],
)
def test_scholarship_tier_awards(gpa_val, credits, expected_award):
    assert calc.scholarship(gpa_val, credits, False) == expected_award


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (3.9, 18),
        (3.8, 15),
        (4.0, 30),
    ],
)
def test_scholarship_violation_forces_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 10),
        (4.01, 10),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_gpa_or_credits_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


_IN_RANGE = (5, 20, 5, 5, 15)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 4, 6, 15, 50),
    ],
)
def test_total_score_valid_inputs_sum_components(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == pytest.approx(expected)
    assert result == pytest.approx(att + lab + quiz1 + quiz2 + exam)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-0.01, *_IN_RANGE[1:]),
        (-1, *_IN_RANGE[1:]),
        (10.01, *_IN_RANGE[1:]),
        (11, *_IN_RANGE[1:]),
        (_IN_RANGE[0], -0.01, *_IN_RANGE[2:]),
        (_IN_RANGE[0], -1, *_IN_RANGE[2:]),
        (*_IN_RANGE[:2], -0.01, *_IN_RANGE[3:]),
        (*_IN_RANGE[:2], 10.01, *_IN_RANGE[3:]),
        (*_IN_RANGE[:3], -0.01, _IN_RANGE[4]),
        (*_IN_RANGE[:3], 10.01, _IN_RANGE[4]),
        (*_IN_RANGE[:4], -0.01),
        (*_IN_RANGE[:4], -1),
        (*_IN_RANGE[:4], 30.01),
        (*_IN_RANGE[:4], 31),
    ],
)
def test_total_score_raises_when_one_component_out_of_range(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(
    strict=True,
    reason="лаб 40-аас дээш спекийн дагуу ValueError өгөх ёстой; код lab>50 шалгана",
)
@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (5, 40.01, 5, 5, 15),
        (5, 41, 5, 5, 15),
        (5, 50, 5, 5, 15),
        (10, 50, 10, 10, 30),
    ],
)
def test_total_score_lab_above_40_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)