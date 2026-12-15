# Лаб 13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

**F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)**

- **Нэр:** Г. Нармандах
- **Код:** B232270057
- **Репозитори:** https://github.com/Narmandah-cyber/F.CSA313-lab13-autogen

## Орчин

```
$ python3 --version
Python 3.14.6

$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Баримт: `results/env.txt`. macOS 26.6.2, venv. `calc.py` нь starter-тэй яг ижил —
`git diff <Starter commit> HEAD -- calc.py` хоосон байна.

---

## Хэсэг A — Pynguin: хайлтад суурилсан үүсгэлт

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin \
        --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

### Хамралт

```
calc.py      39      0     30      0   100%
======================== 27 passed, 2 xfailed in 0.72s =========================
results/cov-pynguin.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

| Хэмжүүр | Утга |
|---|---|
| Үүссэн тест | **29** (`test_0` … `test_28`) |
| Line | **39/39 = 100.0%** |
| Branch | **30/30 = 100.0%** |
| Үр дүн | 27 passed, 2 xfailed |

Баримт: `results/pynguin-run.txt`, `results/pytest-pynguin.txt`,
`results/cov-pynguin.json`, `results/covpct-pynguin.txt`, `pynguin-report/`
(Pynguin-ий өөрийн тайлан: анхдагч алгоритм DYNAMOSA, `statistics.csv`).

Pynguin санамсаргүй хайлт хийдэг тул ажиллуулах бүрт өөр тест үүснэ. Доорх
ажиглалтууд энэ репод commit хийгдсэн `tests_pynguin/test_calc.py`-ийн тухай.

### Үүссэн тестүүдийн ажиглалт

**1. `test_1` — assertion нь «одоо юу хийж байгааг» тэмдэглэдэг (regression маягийн):**

```python
def test_1():
    var_69 = calc_.scholarship(gpa_val=False, credits=3360.85, has_violation=())
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_69)
```

`gpa_val=False` (= 0), кредит 3360.85 (бутархай), зөрчил нь хоосон tuple. Дараа нь
`gpa`-д жагсаалтын оронд **0 гэсэн тоо** өгсөн бөгөөд `if not scores:` нөхцөлд
`not 0` үнэн болдог тул «Дүнгүй голч бодох боломжгүй» гэсэн `ValueError` гарсан.
Хүн ингэж тест бичихгүй: «хоосон жагсаалт» гэсэн санаа нь энд санамсаргүйгээр
«0» гэсэн тоогоор шалгагдсан байна. Pynguin кодыг ажиллуулаад гарсан үр дүнг
(0, `ValueError`) шууд assertion болгон хадгалдаг — спецификацийг огт хардаггүй.

**2. `test_3` — boolean-ыг тоо болгон ашигласан:**

```python
def test_3():
    var_69 = calc_.scholarship(gpa_val=True, credits=144, has_violation=set())
    assert var_69 == 0
    var_98 = calc_.total_score(att=var_69, lab=var_69, quiz1=var_69, quiz2=var_69, exam=var_69)
    assert var_98 == 0
```

`gpa_val=True` (= 1 → голч 3.0-аас бага тул 0), `has_violation=set()` (хоосон
олонлог = худал). Python-д `bool` нь `int`-ийн дэд төрөл тул «ажилладаг».
`calc.py`-д type hint байхгүй тул Pynguin ямар ч төрлийн объект оролдож үздэг.

**3. `test_10` — `@pytest.mark.xfail(strict=True)` яагаад тавигдсан бэ:**

```python
@pytest.mark.xfail(strict=True)
def test_10():
    var_1 = calc_.scholarship
    var_38 = calc_.gpa(scores=[True])
    assert var_38 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.gpa(scores=var_1)
```

Сүүлийн мөрөнд `gpa`-д **функц** (`calc_.scholarship`) өгсөн. Функц нь «үнэн»
утгатай тул `if not scores:` шалгалтыг давж, дараа нь `for s in scores` дээр
`TypeError: 'function' object is not iterable` гарна. Pynguin `ValueError`-ийг
хүлээгдсэн онцгой тохиолдол гэж үздэг, харин **өөр төрлийн** (энд `TypeError`)
гарвал тестийг `xfail(strict=True)` болгож хадгалдаг. Энэ нь алдаа олсон гэсэн
үг **биш** — «ийм утгагүй оролтод код ийм exception шиддэг» гэсэн тэмдэглэл л.
`test_28` ч мөн адил: `complex` тоог `<` -оор харьцуулахад `TypeError` гарна.

### Хүний бичсэн тестээс юугаараа ялгаатай вэ

| | Pynguin | Хүний бичсэн тест |
|---|---|---|
| Нэр | `test_0` … `test_28`, `var_69`, `var_129` | `test_letter_grade_90_is_A` гэх мэт зорилготой |
| Оролт | bytes, lambda, `set()`, `complex(...)`, функц, `repr` | Спецификацийн муж, заагийн утга |
| Assertion-ий эх үүсвэр | Кодын **одоогийн** гаралт | **Спецификаци** |
| Давхардал | `scholarship(gpa_val=True, credits=144, ...)` 11 тестэд давтагдана | Нэг санаа — нэг тест |
| Зорилго | Хамралтыг дээд зэргээр нэмэгдүүлэх | Шаардлагыг шалгах |

### Асуулт: Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** `total_score`-ийг амжилттай (exception-гүй) дуудсан ердөө гурван тест
байгаа (`test_3`, `test_15`, `test_25`) бөгөөд оролт нь бүгд 0, нэг нь `exam=3`
— бодит оноо, заагийн ойролцоох утгыг нэг ч удаа туршаагүй; бусад бүх дуудлага
мужаас хол (−2766, 2444.28) эсвэл буруу төрлийн утгаар `ValueError` руу орсон.
Энэ ажиллуулалтад алдаатай зан төлөвийг «зөв» гэж assert хийсэн тест **гараагүй**,
гэхдээ энэ нь азын хэрэг: Pynguin-ий assertion нь кодын одоогийн гаралтыг
тэмдэглэдэг тул алдаатай оролт өгсөн бол буруу үр дүнг «зөв» гэж бичих байсан —
түүнд спецификаци (oracle) байхгүй тул «энэ буруу» гэж хэлэх боломж зарчмын хувьд
алга. **Line 100% / Branch 100%** нь «мөр, салаа бүр ядаж нэг удаа гүйцэтгэгдсэн»
гэсэн үг болохоос «гаралт бүр зөв» гэсэн үг биш.

---

## Хэсэг B — Hypothesis: шинж чанарт суурилсан тест

### B1 — Шинж чанарууд ба нуугдсан алдааг олсон нь

`tests_hypothesis/test_properties.py`-д **11 шинж чанар**, Лекц 13-ын каталогоос
**5 өөр төрөл**. Бүгдийг `calc.py`-гийн толгойн спецификациас (oracle) гаргасан:

| # | Функц | Төрөл | Шинж чанар |
|---|---|---|---|
| P1 | `letter_grade` | Гаралтын олонлог | 0..100 оноонд үр дүн ∈ {A, B, C, D, F} |
| P2 | `letter_grade` | Алдааны гэрээ | < 0 эсвэл > 100 → `ValueError` |
| P3 | `letter_grade` | Монотон | a ≤ b ⇒ дүн(a) ≤ дүн(b) |
| P4 | `gpa` | Муж / инвариант | 0 ≤ голч ≤ 4 |
| P5 | `gpa` | Метаморф | дараалал солих, жагсаалт давхардуулахад голч өөрчлөгдөхгүй |
| P10 | `gpa` | Алдааны гэрээ | хоосон жагсаалт, мужаас гадуур оноо → `ValueError` |
| P6 | `scholarship` | Гаралтын олонлог | үр дүн ∈ {0, 50, 70, 100}; зөрчилтэй бол 0 |
| P7 | `scholarship` | Монотон | кредит тогтмол, голч өсөхөд тэтгэлэг буурахгүй |
| P11 | `scholarship` | Алдааны гэрээ | голч ∉ [0, 4] эсвэл кредит < 0 → `ValueError` |
| **P8** | `total_score` | **Алдааны гэрээ, талбар бүрд** | бусад нь хүчинтэй; **НЭГ** талбарыг −5..60 өргөн мужаас авна: мужаас гадуур (доод БА дээд тал) → `ValueError`, дотор → `ValueError` өгөхгүй |
| P9 | `total_score` | Муж / инвариант | таван талбарыг бүгдийг −5..60-аас; утга буцаасан бол 0 ≤ үр дүн ≤ 100 |

### Сөрөг жишээ (shrinking)

```
$ pytest tests_hypothesis --hypothesis-profile=thorough 2>&1 | tee results/hypothesis-bug.txt

E           Failed: DID NOT RAISE <class 'ValueError'>
E           Failing test case: test_p8_total_score_error_contract(
E               base={'att': 0,
E                   'lab': 0,
E                   'quiz1': 0,
E                   'quiz2': 0,
E                   'exam': 0},  # or any other generated value
E               field='lab',
E               value=41,
E           )

FAILED tests_hypothesis/test_properties.py::test_p8_total_score_error_contract
========================= 1 failed, 10 passed in 2.40s =========================
```

Баримт: `results/hypothesis-bug.txt`

**Тайлбар.** Hypothesis хамгийн жижиг сөрөг жишээ болгон
`total_score(att=0, lab=41, quiz1=0, quiz2=0, exam=0)`-ийг гаргасан: бусад бүх
талбар 0, зөвхөн **лаб = 41**. Спецификацид «лаб **0-40**; гадуур бол ValueError»
гэсэн тул 41 нь `ValueError` өгөх ёстой, гэтэл функц **41 гэж буцаадаг**. Кодоос
шалтгааныг нь харахад:

```python
62:    if lab < 0 or lab > 50:
63:        raise ValueError("Лаб 0-40 хооронд")
```

Алдааны мессеж нь хүртэл «0-40» гэж байхад нөхцөл нь `lab > 50` байна. Тиймээс
**41–50** гэсэн лабын оноо хүлээн авагдана. Үр дагавар нь спецификацийн
«буцаах утга ҮРГЭЛЖ 0-100» гэсэн заалтыг ч зөрчдөг: `total_score(10, 50, 10, 10, 30)`
= **110**. Shrinking-ийн ач холбогдол: санамсаргүй 41..50 хоорондох ямар ч утга,
бусад талбарын ямар ч хүчинтэй утгаар алдаа илэрч болох байсан ч Hypothesis
тэдгээрийг **заагаас дөнгөж гарсан 41**, бусдыг **0** болгож хумисан — алдааны
шалтгаан шууд харагдана.

### Тохиргоо чухал: илрүүлэх давтамж

`hypothesis-detection-rate.sh` нь тест бүрийг 20 удаа **шинээр** (`.hypothesis/`
мэдээллийн санг устгаж) ажиллуулж, хэд нь алдааг олсныг тоолдог:

```
default   test_p8_total_score_error_contract               олсон:  8 / 20
default   test_p9_total_score_always_between_0_and_100     олсон:  0 / 20
thorough  test_p8_total_score_error_contract               олсон: 20 / 20
thorough  test_p9_total_score_always_between_0_and_100     олсон:  0 / 20
```

Баримт: `results/hypothesis-detection-rate.txt`
(`default` = 100 жишээ, `thorough` = 1000 жишээ — `tests_hypothesis/conftest.py`)

| | 100 жишээ | 1000 жишээ |
|---|---|---|
| **P8** — нэг талбар өргөн мужаас, бусад нь хүчинтэй | 8/20 (**40%**) | 20/20 (**100%**) |
| **P9** — таван талбар бүгд өргөн мужаас | 0/20 (0%) | 0/20 (0%) |

Хоёр дүгнэлт гарна:

1. **Жишээний тоо чухал.** P8 анхдагч 100 жишээгээр 20 ажиллуулалтын ердөө 8-д нь
   алдааг олсон — өөрөөр хэлбэл **60%-д нь ногоон** гарсан. Тиймээс
   `results/hypothesis-bug.txt`-ийг `--hypothesis-profile=thorough`-ээр гаргасан.
2. **Генераторын бүтэц үүнээс ч чухал.** «Буцаах утга үргэлж 0–100» гэсэн P9 нь
   спецификацийн хамгийн шууд заалт ч 1000 жишээнд ч **нэг ч удаа** олсонгүй.
   Алдааг илрүүлэхийн тулд таван талбар нэгэн зэрэг таарах ёстой: ирц ≤ 10,
   сорилууд ≤ 10, шалгалт ≤ 30, лаб 41–50, нийлбэр > 100 — ийм хослол санамсаргүй
   үүсгэлтэд бараг гардаггүй. P8 харин «нэг талбар л гадуур, бусад нь хүчинтэй»
   гэж бүтэцлэгдсэн тул алдаатай бүсэд хамаагүй их ойртдог. Багшийн хэмжилт ч
   ижил: 0–100 гэсэн шинж 5000 жишээнд олоогүй. **Шинж ногоон байгаа нь алдаагүйн
   баталгаа биш.**

### B2 — Сөрөг жишээг тогтоох: `@example` + `xfail(strict=True)`

Олдсон сөрөг жишээ зөвхөн `.hypothesis/` мэдээллийн санд хадгалагддаг бөгөөд тэр
хавтас `.gitignore`-д байгаа. B1-ийн хэмжилтээр анхдагч тохиргоо алдааг
20-оос 8 удаа л олдог тул багшийн шинэ clone дээр тест **ногоон** гарч, олдсон
алдаа «алга болох» магадлалтай. Тиймээс сөрөг жишээг кодонд тогтоосон:

```python
BUG_REASON = "НУУЦ АЛДАА calc.py:62 — `lab > 50`, спецификаци «лаб 0-40»: lab 41-50 ValueError өгдөггүй"

@pytest.mark.parametrize(
    "field,side", [_p8_case(f, s) for f in sorted(SPEC_RANGES) for s in ("low", "high")]
)   # зөвхөн ("lab", "high") нь xfail(strict=True, reason=BUG_REASON)
@given(base=_valid_args(), k=st.integers(min_value=0, max_value=19))
@example(base={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, k=0)
def test_p8_total_score_error_contract(field, side, base, k):
    lo, hi = SPEC_RANGES[field]
    value = lo - 1 - (k % 5) if side == "low" else hi + 1 + k
    with pytest.raises(ValueError):
        calc.total_score(**{**base, field: value})
```

**B1-ээс хийсэн бүтцийн өөрчлөлт ба шалтгаан.** Эхлээд B1-ийн P8-ийг бүхэлд нь
`xfail` болгож туршсан: тест `@example` дээр шууд унаад Hypothesis санамсаргүй
үүсгэлтээ хийхгүй зогсдог тул бусад талбарын (ирц, сорил, шалгалт) алдааны гэрээ
шалгагдахаа больж, хамралт **Line 35/39, Branch 26/30** болж буурсан. Тиймээс P8-ийг
**талбар × тал** гэсэн 10 тусдаа тохиолдол болгон задалсан — багшийн «талбар бүрд,
доод БА дээд талд» гэсэн заалтад ч яг таарна. Зөвхөн `lab-high` нь `xfail`; бусад 9
нь ногоон бөгөөд хамралт хэвээр. `@example`-ийн утга нь B1-д Hypothesis-ийн
олсон жишээтэй ижил: `lab-high` дээр `k=0` → `value = 40 + 1 + 0 = 41`, бусад бүгд 0.
(Hypothesis 6.170.36 үүнийг `.hypothesis/patches/2026-12-15--4ac77ab9.patch` файлд
`@example(...).via("discovered failure")` гэж өөрөө санал болгосон.) B1-д P8-ийн
«дотор бол ValueError өгөхгүй» гэсэн хагасыг шинэ **P12** шинж (бүх талбар хүчинтэй →
үр дүн = нийлбэр, 0..100) авсан.

**P9-ийн `@example` — гараар байгуулсан.** P9-ийг Hypothesis **олоогүй** (B1-д
40 ажиллуулалтад 0). Гэвч санамсаргүй үүсгэлтэд маш ховор ч олох боломжтой тул
багшийн clone дээр гэнэт улаан болохгүйн тулд P8-ийн олсон `lab=41`-ээс бусад
талбарыг дээд утгаар нь авч `@example(att=10, lab=41, quiz1=10, quiz2=10, exam=30)`
(= **101**) гэж гараар байгуулж, мөн `xfail(strict=True)` болгосон. Үүнийг Hypothesis
олсон мэт харуулахгүйн тулд кодын тайлбарт ч тодорхой бичсэн.

**`strict=True` яагаад:** хэрэв хэн нэгэн `calc.py:62`-ыг `lab > 40` болгож засвал
`xfail` тестүүд **XPASS** болж, `strict=True` нь тэдгээрийг **улаан** болгоно —
«алдаа засагдсан, тэмдэглэгээгээ арилга» гэсэн дохио. `calc.py`-г засаагүй.

### Хамралт

```
calc.py      39      0     30      0   100%
XFAIL tests_hypothesis/test_properties.py::test_p8_total_score_error_contract[lab-high] - НУУЦ АЛДАА calc.py:62 — `lab > 50`, спецификаци «лаб 0-40»: lab 41-50 ValueError өгдөггүй
XFAIL tests_hypothesis/test_properties.py::test_p9_total_score_always_between_0_and_100 - НУУЦ АЛДАА calc.py:62 — `lab > 50`, спецификаци «лаб 0-40»: lab 41-50 ValueError өгдөггүй → нийлбэр 100-аас давна
======================== 19 passed, 2 xfailed in 0.40s =========================
results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

| Хэмжүүр | Утга |
|---|---|
| Шинж чанар | **12** (P1–P12), 5 төрөл |
| pytest-ийн тест | **21** (P8 нь 10 тохиолдол) |
| Үр дүн | **19 passed, 2 xfailed** |
| Line | **39/39 = 100.0%** |
| Branch | **30/30 = 100.0%** |

Баримт: `results/pytest-hypothesis.txt`, `results/cov-hypothesis.json`,
`results/covpct-hypothesis.txt`

---

## Хэсэг C — LLM: хоёр AI-гийн уралдаан

| | AI 1 | AI 2 |
|---|---|---|
| Хэрэгсэл | Google Gemini (вэб, үнэгүй түвшин) | OpenAI ChatGPT (вэб, үнэгүй түвшин) |
| Prompt, хариу | `prompts/ai1.md` | `prompts/ai2.md` |
| Тест | `tests_ai1/test_calc.py` | `tests_ai2/test_calc.py` |

Хоёуланд нь **шинэ чатад, яг ижил prompt** өгсөн (Лекц 13-ын жишээ prompt дээр «нэг
файлд, `import calc`» гэж нэмсэн), дараа нь `calc.py`-г спецификацитай нь бүтнээр өгсөн.

### Үр дүн

| | Gemini | ChatGPT |
|---|---|---|
| Prompt 1: тест | 51 | 80 |
| Түүхий ажиллуулалт | 1 failed, 50 passed | 4 failed, 76 passed |
| Ангилсны дараа (**өмнө**) | 50 passed, 1 xfailed | 76 passed, 4 xfailed |
| Хамралт **өмнө** | Line 39/39 = 100.0%, Branch 30/30 = 100.0% | Line 39/39 = 100.0%, Branch 30/30 = 100.0% |
| Prompt 2 (давталт): шинэ тест | 19 | 41 |
| Давталтын түүхий ажиллуулалт | 69 passed, 1 xfailed | 18 failed, 99 passed, 4 xfailed |
| Ангилсны дараа (**дараа**) | 69 passed, 1 xfailed | 99 passed, 13 xfailed |
| Хамралт **дараа** | Line 39/39 = 100.0%, Branch 30/30 = 100.0% | Line 39/39 = 100.0%, Branch 30/30 = 100.0% |

Баримт: `results/pytest-ai{1,2}-raw.txt`, `pytest-ai{1,2}-before.txt`,
`cov-ai{1,2}-before.json`, `pytest-ai{1,2}-iter-raw.txt`, `pytest-ai{1,2}-after.txt`,
`cov-ai{1,2}-after.json`

### Засварын бүртгэл — улаан тест бүрийг спецификацитай тулгасан нь

| # | AI | Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|---|---|
| 1 | Gemini | `test_total_score_out_of_range_raises[5-41-5-5-15]` | `DID NOT RAISE <class 'ValueError'>` | **Код** — спек «лаб 0-40», `calc.py:62` `lab > 50` | Устгаагүй — `xfail(strict=True)` |
| 2 | ChatGPT | `test_total_score_rejects_invalid_components[lab-above-max]` (лаб 40.01) | `DID NOT RAISE <class 'ValueError'>` | **Код** | `xfail(strict=True)` |
| 3 | ChatGPT | `…[lab-50-invalid]` (лаб 50) | `DID NOT RAISE <class 'ValueError'>` | **Код** | `xfail(strict=True)` |
| 4 | ChatGPT | `…[lab-invalid-total-101]` (10, 41, 10, 10, 30) | `DID NOT RAISE <class 'ValueError'>` | **Код** | `xfail(strict=True)` |
| 5 | ChatGPT | `…[lab-invalid-total-110]` (10, 50, 10, 10, 30) | `DID NOT RAISE <class 'ValueError'>` | **Код** | `xfail(strict=True)` |
| 6 | ChatGPT (давталт) | `test_total_score_output_invariant[…-40.5]`, `[…-45]`, `[…-49.99]` × 3 хослол = **9** | `assert 0 <= result <= 100` (жишээ нь 9.9 + 40.5 + 9.9 + 9.9 + 29.9 = 100.1) | **Код** — спек «буцаах утга ҮРГЭЛЖ 0-100» | `pytest.param(..., marks=BUG)` → `xfail(strict=True)` |
| 7 | ChatGPT (давталт) | `test_letter_grade_rejects_non_finite_scores[nan]`, `test_gpa_rejects_non_finite_scores[nan]`, `test_scholarship_rejects_non_finite_gpa[nan]`, `test_scholarship_rejects_invalid_special_credits[nan]`, `test_total_score_rejects_non_finite_components[nan-0…4]` = **9** | `DID NOT RAISE <class 'ValueError'>` | **AI** — hallucination | **ЗАСАВ:** `float("nan")`-ийг параметрээс хассан, `±inf`-ийг үлдээсэн |

**Мөр 7 яагаад «AI буруу» вэ.** Спецификацид NaN огт дурдагдаагүй — бүх заалт тоон
мужаар («0-100», «0-4», «0+») бичигдсэн. ChatGPT өөрөө ч «`NaN`-ийг зөвшөөрөгдсөн тоон
мужид багтахгүй **гэж үзэв**» гэж хариундаа бичсэн: энэ нь спецификацаас уншсан шаардлага
биш, AI-ийн **нэмж зохиосон** шаардлага. Python-д `nan < 0` ба `nan > 100` хоёулаа худал
тул код NaN-ийг хүлээн авдаг — бодит системд энэ нь асуудал байж магадгүй, гэхдээ энэ
лабын oracle (docstring)-оор «код спекийг зөрчсөн» гэж үзэх үндэслэлгүй. `±inf` нь
мужаас гадуур тул `ValueError` өгдөг, тэр тестүүд ногоон тул үлдээсэн.

**Тайлбар дахь hallucination (Gemini).** Gemini давталтын хариундаа «gpa: 0-ээс 100-аас
гадуурх оролттой scores жагсаалт… ValueError үүсэх эсэх» шалгагдаагүй гэсэн, гэтэл
түүний эхний багцад `test_gpa_invalid_score_raises` (`[-1]`, `[101]`, `[90, -5]`) аль
хэдийн байсан. Тест улаан болоогүй тул засвар хэрэггүй, гэвч AI өөрийн бичсэн тестийн
тухай буруу мэдэгдэл хийсэн жишээ.

**Устгасан тест: 0.** Нуугдсан алдааг барьсан 14 тест (1 + 4 + 9) бүгд `xfail(strict=True)`-ээр
хадгалагдсан.

### Хамралтаар давталт хийсэн нь

Лекц 13-ын мөчлөгөөр (хэмжих → дутуу мөрийг AI-д хэлэх → нэмэлт тест) нэг давталт
хийсэн. Гэвч хоёр AI-ийн эхний багц аль хэдийн **Line 39/39, Branch 30/30** байсан тул
`term-missing`-ийн **Missing багана хоосон** — AI-д хэлэх дутуу мөр байгаагүй. Тиймээс
хамралтын гаралт болон улаан тестүүдийг өгөөд «хамралт 100% ч спецификацийн аль заалт
шалгагдаагүй вэ» гэж асуусан.

| | Gemini өмнө → дараа | ChatGPT өмнө → дараа |
|---|---|---|
| Line | 39/39 = 100.0% → 39/39 = 100.0% | 39/39 = 100.0% → 39/39 = 100.0% |
| Branch | 30/30 = 100.0% → 30/30 = 100.0% | 30/30 = 100.0% → 30/30 = 100.0% |
| Тест | 51 → 70 | 80 → 112 |
| Нуугдсан алдааг барьсан тест | 1 → 1 | 4 → 13 |

Хамралт **нэг ч цэгээр өөрчлөгдөөгүй**, гэвч хоёр давталтын үнэ цэнэ огт өөр байв:
Gemini-ийн 19 шинэ тест бүгд ногоон, ямар ч шинэ мэдээлэл өгөөгүй (89.999 гэх мэт
давтагдсан зааг). ChatGPT харин спецификацийн «буцаах утга ҮРГЭЛЖ 0-100» гэсэн
заалтыг заагийн ойролцоо бодит утгуудаар (9.9, 40.5, 29.9…) шалгаж алдааг **9 өөр
замаар** дахин барьсан — Hypothesis-ийн P9 нь яг энэ шинжийг 1000 жишээнд ч олж
чадаагүй. Хамралт ханасан үед хамралтад суурилсан давталт юу ч хэмжиж чадахгүй;
давталтын үнэ цэнийг зөвхөн спецификаци тодорхойлсон.

### Асуулт: аль нэг AI нуугдсан алдааг олсон уу?

**Хоёулаа олсон**, эхний prompt-оор. Gemini нэг тест (`lab=41`), ChatGPT дөрвөн тест
(`40.01`, `50`, нийлбэр 101, нийлбэр 110), давталтын дараа нийт 13. Хоёулаа давталтын
хариундаа «тест зөв, код буруу» гэж зөв дүгнэсэн.

**Яагаад зөвхөн спецификацийг өгсөн үед л олох боломжтой вэ.** Алдаа нь кодын
**доторх** зөрчил биш, код ба шаардлагын **хоорондох** зөрчил: `lab > 50` гэсэн нөхцөл
өөрөө зөрчилгүй, ажилладаг. Зөвхөн кодыг харсан хүн, AI эсвэл Pynguin «лаб 0-50 бол
хүчинтэй» гэж дүгнээд тэр зан төлөвийг баталгаажуулсан тест бичих байсан — яг
Pynguin-ий хийдэг шиг. Харин docstring-ийн «лаб 0-40» гэсэн **oracle** байгаа үед л
41–50 гэсэн утга «буруу» болж хувирна. AI-ууд заагийн утгыг (40, 41) спецификацаас
сонгосон тул шууд алдааны бүс рүү оносон.
