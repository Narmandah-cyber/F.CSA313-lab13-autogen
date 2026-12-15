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
