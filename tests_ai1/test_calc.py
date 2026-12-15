# AI 1 — Gemini-ийн бичсэн тест (prompts/ai1.md). Засвар: AI-ийн кодыг ӨӨРЧЛӨӨГҮЙ;
# нуугдсан алдааг барьсан 1 тохиолдлыг устгалгүй xfail(strict=True)-ээр тэмдэглэв (README, Хэсэг C).

import pytest

import calc

BUG = pytest.mark.xfail(strict=True, reason="НУУЦ АЛДАА calc.py:62 — `lab > 50`, спецификаци «лаб 0-40»: AI зөв, КОД буруу")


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


@pytest.mark.parametrize("invalid_score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 80, 70, 60, 0], 2.0),
    ],
)
def test_gpa_valid_cases(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("empty_scores", [[], ()])
def test_gpa_empty_raises(empty_scores):
    with pytest.raises(ValueError):
        calc.gpa(empty_scores)


@pytest.mark.parametrize("invalid_scores", [[-1], [101], [90, -5]])
def test_gpa_invalid_score_raises(invalid_scores):
    with pytest.raises(ValueError):
        calc.gpa(invalid_scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (4.0, 15, True, 0),
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.79, 12, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (3.39, 15, False, 50),
        (2.99, 15, False, 0),
        (0.0, 0, False, 0),
    ],
)
def test_scholarship_boundaries_and_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -1, False),
        (-1.0, -1, True),
    ],
)
def test_scholarship_invalid_inputs_raise(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
    ],
)
def test_total_score_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=BUG),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ===================== Давталт 1 (prompts/ai1.md, 2-р prompt) — AI-ийн нэмсэн шинэ тестүүд =====================

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (59.999, "F"),
        (69.999, "D"),
        (79.999, "C"),
        (89.999, "B"),
    ],
)
def test_letter_grade_fractional_upper_bounds(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("bad_scores", [[-0.01], [100.01], [85.0, 105.0]])
def test_gpa_propagates_value_error_for_out_of_range_scores(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (3.8, 0, False, 50),
        (3.8, 11, False, 50),
        (3.4, 0, False, 50),
        (3.0, 15, False, 50),
        (3.0, 0, True, 0),
        (3.4, 12, True, 0),
    ],
)
def test_scholarship_credit_and_violation_interactions(
    gpa_val, credits, has_violation, expected
):
    result = calc.scholarship(gpa_val, credits, has_violation)
    assert result == expected


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (0, 40, 0, 0, 0),
        (10, 0, 0, 0, 0),
        (0, 0, 10, 0, 0),
        (0, 0, 0, 10, 0),
        (0, 0, 0, 0, 30),
        (10, 40, 10, 10, 30),
    ],
)
def test_total_score_result_within_0_to_100_range(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100
