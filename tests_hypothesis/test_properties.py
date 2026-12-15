"""
Лаб 13 — Хэсэг B: Hypothesis-ээр шинж чанарт суурилсан тест.

Шинж чанар бүрийг calc.py-гийн толгойн СПЕЦИФИКАЦИ-аас (oracle) шууд гаргасан,
кодын хэрэгжилтийг харж биш. Лекц 13-ын каталогоос 5 өөр төрөл ашигласан:

  [ОЛОНЛОГ]   гаралтын олонлог   — P1, P6
  [ГЭРЭЭ]     алдааны гэрээ       — P2, P8, P10, P11
  [МОНОТОН]   монотон чанар       — P3, P7
  [ИНВАРИАНТ] муж / инвариант     — P4, P9, P12
  [МЕТАМОРФ]  метаморф харьцаа    — P5

total_score-ийн оролтыг спецификацийн мужаас ӨРГӨН (-5..60) үүсгэдэг —
зөвхөн хүчинтэй мужид үүсгэвэл заагийн гаднах алдаа хэзээ ч олдохгүй.

B2: P8 ба P9 нь calc.py-гийн нуугдсан алдааг (мөр 62, `lab > 50`, спецификаци 0-40)
барьдаг. Олдсон сөрөг жишээ зөвхөн .hypothesis/ (gitignore-д) хавтсанд хадгалагддаг
тул @example-ээр ТОГТООЖ, @pytest.mark.xfail(strict=True)-ээр тэмдэглэсэн:
  * P8-ийн @example — B1-д Hypothesis-ийн олсон сөрөг жишээ (base бүгд 0, lab=41).
    B2-т P8-ийг талбар × тал (10 тохиолдол) болгож задалсан: бүхэл P8-ийг xfail болговол
    Hypothesis @example дээр унаад зогсож, бусад талбарын хамралт алга болдог.
  * P9-ийн @example — Hypothesis ОЛООГҮЙ (40 ажиллуулалтад 0): P8-ийн олсон lab=41-ээс
    ГАРААР байгуулсан — бусад талбарыг дээд утгаар нь: 10 + 41 + 10 + 10 + 30 = 101.
strict=True: алдаа засагдвал (XPASS) тест улаан болж, тэмдэглэгээг арилгахыг сануулна.
"""

from hypothesis import example, given, strategies as st
import pytest

import calc

GRADE_ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
valid_scores = st.lists(valid_score, min_size=1, max_size=20)
invalid_score = st.one_of(
    st.floats(max_value=0, exclude_max=True, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100, exclude_min=True, allow_nan=False, allow_infinity=False),
)
valid_gpa = st.floats(min_value=0, max_value=4, allow_nan=False)
valid_credits = st.integers(min_value=0, max_value=40)

# Спецификацийн хүчинтэй муж (docstring): ирц 0-10, лаб 0-40, сорил 0-10, шалгалт 0-30
SPEC_RANGES = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}
WIDE_MIN, WIDE_MAX = -5, 60
wide = st.integers(min_value=WIDE_MIN, max_value=WIDE_MAX)


def _valid_args():
    """total_score-ийн бүх оролтыг спецификацийн ХҮЧИНТЭЙ мужаас үүсгэнэ."""
    return st.fixed_dictionaries(
        {k: st.integers(min_value=lo, max_value=hi) for k, (lo, hi) in SPEC_RANGES.items()}
    )


# ---------------------------------------------------------------- letter_grade

@given(score=valid_score)
def test_p1_letter_grade_in_valid_set(score):
    """P1 [ОЛОНЛОГ] 0..100 оноонд үсэг заавал {A,B,C,D,F}-ийн нэг."""
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=invalid_score)
def test_p2_letter_grade_out_of_range_raises(score):
    """P2 [ГЭРЭЭ] 0-ээс бага эсвэл 100-аас их оноо ValueError өгнө."""
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(a=valid_score, b=valid_score)
def test_p3_letter_grade_monotonic(a, b):
    """P3 [МОНОТОН] Оноо өсөхөд үсгэн дүн хэзээ ч буурахгүй."""
    lo, hi = min(a, b), max(a, b)
    assert GRADE_ORDER[calc.letter_grade(lo)] <= GRADE_ORDER[calc.letter_grade(hi)]


# ------------------------------------------------------------------------- gpa

@given(scores=valid_scores)
def test_p4_gpa_within_0_and_4(scores):
    """P4 [ИНВАРИАНТ] Голч үргэлж 0..4 мужид."""
    assert 0.0 <= calc.gpa(scores) <= 4.0


@given(scores=valid_scores, data=st.data())
def test_p5_gpa_metamorphic_permutation_and_duplication(scores, data):
    """P5 [МЕТАМОРФ] Дарааллыг сольж, эсвэл жагсаалтыг давхардуулахад голч өөрчлөгдөхгүй."""
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))
    assert calc.gpa(scores + scores) == pytest.approx(calc.gpa(scores))


@given(scores=st.lists(valid_score, max_size=5), bad=invalid_score, data=st.data())
def test_p10_gpa_error_contract(scores, bad, data):
    """P10 [ГЭРЭЭ] Хоосон жагсаалт, эсвэл мужаас гадуур оноо агуулсан жагсаалт ValueError өгнө."""
    with pytest.raises(ValueError):
        calc.gpa([])
    pos = data.draw(st.integers(min_value=0, max_value=len(scores)))
    with pytest.raises(ValueError):
        calc.gpa(scores[:pos] + [bad] + scores[pos:])


# ----------------------------------------------------------------- scholarship

@given(g=valid_gpa, c=valid_credits, v=st.booleans())
def test_p6_scholarship_in_allowed_set_and_violation_zero(g, c, v):
    """P6 [ОЛОНЛОГ] Тэтгэлэг {0,50,70,100}-ийн нэг; зөрчилтэй бол заавал 0."""
    result = calc.scholarship(g, c, v)
    assert result in {0, 50, 70, 100}
    if v:
        assert result == 0


@given(g1=valid_gpa, g2=valid_gpa, c=valid_credits)
def test_p7_scholarship_monotonic_in_gpa(g1, g2, c):
    """P7 [МОНОТОН] Кредит тогтмол үед голч өсөхөд тэтгэлэг буурахгүй."""
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


@given(
    bad=st.one_of(
        st.tuples(st.floats(max_value=0, exclude_max=True, allow_nan=False, allow_infinity=False), valid_credits),
        st.tuples(st.floats(min_value=4, exclude_min=True, allow_nan=False, allow_infinity=False), valid_credits),
        st.tuples(valid_gpa, st.integers(max_value=-1)),
    ),
    v=st.booleans(),
)
def test_p11_scholarship_error_contract(bad, v):
    """P11 [ГЭРЭЭ] Голч 0..4-өөс гадуур эсвэл кредит сөрөг бол зөрчилтэй ч бай ValueError."""
    g, c = bad
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


# ----------------------------------------------------------------- total_score

BUG_REASON = "НУУЦ АЛДАА calc.py:62 — `lab > 50`, спецификаци «лаб 0-40»: lab 41-50 ValueError өгдөггүй"


def _p8_case(field, side):
    """Талбар × тал тус бүр тусдаа тест. Зөвхөн лабын ДЭЭД тал нуугдсан алдаанд өртдөг."""
    marks = pytest.mark.xfail(strict=True, reason=BUG_REASON) if (field, side) == ("lab", "high") else ()
    return pytest.param(field, side, marks=marks, id=f"{field}-{side}")


@pytest.mark.parametrize(
    "field,side", [_p8_case(f, s) for f in sorted(SPEC_RANGES) for s in ("low", "high")]
)
@given(base=_valid_args(), k=st.integers(min_value=0, max_value=19))
# B1-д Hypothesis-ийн олсон сөрөг жишээ: base бүгд 0, field='lab', value=41.
# Шинэ бүтцэд value = hi + 1 + k тул lab-high дээр k=0 -> value=41 (яг ижил жишээ).
@example(base={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, k=0)
def test_p8_total_score_error_contract(field, side, base, k):
    """P8 [ГЭРЭЭ] Талбар бүрд, доод БА дээд талд: бусад нь хүчинтэй байхад НЭГ талбарыг
    мужаас гадуур авахад ValueError. Утга -5..60 өргөн мужид: доод -1..-5, дээд hi+1 .. hi+20."""
    lo, hi = SPEC_RANGES[field]
    value = lo - 1 - (k % 5) if side == "low" else hi + 1 + k
    with pytest.raises(ValueError):
        calc.total_score(**{**base, field: value})


@given(args=_valid_args())
def test_p12_total_score_valid_inputs(args):
    """P12 [ИНВАРИАНТ] Бүх талбар спецификацийн мужид бол ValueError гарахгүй, үр дүн нь
    нийлбэртэй тэнцүү ба 0..100 мужид."""
    result = calc.total_score(**args)
    assert result == sum(args.values())
    assert 0 <= result <= 100


@pytest.mark.xfail(strict=True, reason=BUG_REASON + " → нийлбэр 100-аас давна")
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
@example(att=10, lab=41, quiz1=10, quiz2=10, exam=30)  # P8-аас гараар байгуулсан (дээрх тайлбар)
def test_p9_total_score_always_between_0_and_100(att, lab, quiz1, quiz2, exam):
    """P9 [ИНВАРИАНТ] Утга буцаасан бол тэр нь ҮРГЭЛЖ 0..100 хооронд (спецификацийн шууд заалт)."""
    try:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100
