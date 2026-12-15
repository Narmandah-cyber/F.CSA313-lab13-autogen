# AI 2 — ChatGPT-ийн бичсэн тест (prompts/ai2.md). Засвар: AI-ийн кодыг ӨӨРЧЛӨӨГҮЙ;
# нуугдсан алдааг барьсан тохиолдлуудыг устгалгүй xfail(strict=True)-ээр тэмдэглэв (эхний 4 + давталтын 9);
# давталтын NaN хүлээлтийг (спецификацид үндэслэлгүй) хассан. Бүртгэл: README, Хэсэг C.
# test_calc.py
# Тестүүд нь docstring-ийн спецификацид тулгуурласан.
# Синтакс шалгасан; орчинд pytest байхгүй тул тестүүдийг ажиллуулаагүй.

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


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([0], 0.0),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 80], 11 / 3),
        ([59.99, 69.99, 79.99, 89.99, 100], 2.0),
        ([0, 59.99], 0.0),
        ([90, 100], 4.0),
        ([100, 0], 2.0),
    ],
)
def test_gpa(scores, expected):
    result = calc.gpa(scores)

    assert result == pytest.approx(expected)
    assert 0 <= result <= 4


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-0.01],
        [100.01],
        [90, -1, 80],
        [90, 101],
    ],
)
def test_gpa_rejects_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (0.0, 0, 0),
        (2.99, 15, 0),
        (3.0, 0, 50),
        (3.39, 12, 50),
        (3.4, 11, 50),
        (3.4, 12, 70),
        (3.79, 15, 70),
        (3.8, 14, 70),
        (3.8, 15, 100),
        (4.0, 0, 50),
        (4.0, 11, 50),
        (4.0, 12, 70),
        (4.0, 15, 100),
        (4.0, 30, 100),
    ],
)
def test_scholarship_thresholds(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (0.0, 0),
        (3.0, 0),
        (3.4, 12),
        (3.8, 15),
        (4.0, 30),
    ],
)
def test_scholarship_violation_overrides_eligibility(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("has_violation", [False, True])
@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 15),
        (4.01, 15),
        (3.8, -1),
        (-1, -1),
    ],
)
def test_scholarship_rejects_invalid_inputs(
    gpa_val, credits, has_violation
):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (10, 40, 10, 10, 30, 100),
        (8, 35, 7, 9, 25, 84),
        (5.5, 20.25, 3.5, 4.25, 15.5, 49.0),
    ],
)
def test_total_score(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        pytest.param(-0.01, 0, 0, 0, 0, id="att-below-min"),
        pytest.param(10.01, 0, 0, 0, 0, id="att-above-max"),
        pytest.param(0, -0.01, 0, 0, 0, id="lab-below-min"),
        pytest.param(0, 40.01, 0, 0, 0, id="lab-above-max", marks=BUG),
        pytest.param(0, 50, 0, 0, 0, id="lab-50-invalid", marks=BUG),
        pytest.param(10, 41, 10, 10, 30, id="lab-invalid-total-101", marks=BUG),
        pytest.param(10, 50, 10, 10, 30, id="lab-invalid-total-110", marks=BUG),
        pytest.param(0, 50.01, 0, 0, 0, id="lab-over-50"),
        pytest.param(0, 0, -0.01, 0, 0, id="quiz1-below-min"),
        pytest.param(0, 0, 10.01, 0, 0, id="quiz1-above-max"),
        pytest.param(0, 0, 0, -0.01, 0, id="quiz2-below-min"),
        pytest.param(0, 0, 0, 10.01, 0, id="quiz2-above-max"),
        pytest.param(0, 0, 0, 0, -0.01, id="exam-below-min"),
        pytest.param(0, 0, 0, 0, 30.01, id="exam-above-max"),
    ],
)
def test_total_score_rejects_invalid_components(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ===================== Давталт 1 (prompts/ai2.md, 2-р prompt) — AI-ийн нэмсэн шинэ тестүүд =====================

# ЗАСВАР (C): лаб 40.5 / 45 / 49.99 үед нийлбэр 100-аас давдаг — AI зөв, КОД буруу -> xfail(strict=True)
@pytest.mark.parametrize(
    "lab",
    [39.99, 40, pytest.param(40.5, marks=BUG), pytest.param(45, marks=BUG), pytest.param(49.99, marks=BUG)],
)
@pytest.mark.parametrize(
    ("att", "quiz1", "quiz2", "exam"),
    [
        (9.9, 9.9, 9.9, 29.9),
        (10, 9.99, 10, 30),
        (10, 10, 9.99, 30),
    ],
)
def test_total_score_output_invariant(att, lab, quiz1, quiz2, exam):
    try:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        assert lab > 40
    else:
        assert 0 <= result <= 100


@pytest.mark.parametrize(
    "score",
    # ЗАСВАР (C): float("nan") хасав — спецификацид NaN тодорхойлогдоогүй; AI өөрөө «гэж үзэв» гэж таамагласан (hallucination)
    [float("inf"), float("-inf")],
)
def test_letter_grade_rejects_non_finite_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "score",
    # ЗАСВАР (C): float("nan") хасав — спецификацид NaN тодорхойлогдоогүй; AI өөрөө «гэж үзэв» гэж таамагласан (hallucination)
    [float("inf"), float("-inf")],
)
def test_gpa_rejects_non_finite_scores(score):
    with pytest.raises(ValueError):
        calc.gpa([90, score, 80])


@pytest.mark.parametrize(
    "gpa_val",
    # ЗАСВАР (C): float("nan") хасав — спецификацид NaN тодорхойлогдоогүй; AI өөрөө «гэж үзэв» гэж таамагласан (hallucination)
    [float("inf"), float("-inf")],
)
def test_scholarship_rejects_non_finite_gpa(gpa_val):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, 15, False)


@pytest.mark.parametrize(
    "credits",
    # ЗАСВАР (C): float("nan") хасав — спецификацид NaN тодорхойлогдоогүй; AI өөрөө «гэж үзэв» гэж таамагласан (hallucination)
    [float("-inf")],
)
def test_scholarship_rejects_invalid_special_credits(credits):
    with pytest.raises(ValueError):
        calc.scholarship(4.0, credits, False)


@pytest.mark.parametrize("index", range(5))
@pytest.mark.parametrize(
    "invalid_value",
    # ЗАСВАР (C): float("nan") хасав — спецификацид NaN тодорхойлогдоогүй; AI өөрөө «гэж үзэв» гэж таамагласан (hallucination)
    [float("inf"), float("-inf")],
)
def test_total_score_rejects_non_finite_components(
    index, invalid_value
):
    scores = [10, 40, 10, 10, 30]
    scores[index] = invalid_value

    with pytest.raises(ValueError):
        calc.total_score(*scores)
