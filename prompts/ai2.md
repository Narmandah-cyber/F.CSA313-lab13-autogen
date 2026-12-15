# AI 2 — OpenAI ChatGPT

| | |
|---|---|
| Хэрэгсэл | OpenAI ChatGPT, вэб интерфейс (chatgpt.com) |
| Загвар / хувилбар | вэбийн үнэгүй түвшний анхдагч загвар (интерфейс дээрх яг хувилбарын нэрийг тэмдэглэж аваагүй) |
| Огноо | 2026-12-15 |
| Аргачлал | Шинэ чат (өмнөх ярилцлагагүй). AI 1 (Gemini)-д яг ижил prompt өгсөн. |
| Үр дүн | `tests_ai2/test_calc.py` |

## Prompt 1 — тест бичүүлэх (≈ 19:15–19:22, Улаанбаатарын цагаар)

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Тестүүдийг нэг файлд (test_calc.py) бич, модулийг "import calc" гэж импортло. Зөвхөн Python кодыг гарга.
```

Үүний дараа `calc.py`-гийн **бүтэн агуулгыг** (спецификацитай docstring-ийг оруулаад) хуулж өгсөн.

**Хариу:** 80 тест. Файлын толгойд ChatGPT өөрөө: «Синтакс шалгасан; орчинд pytest байхгүй
тул тестүүдийг ажиллуулаагүй» гэж бичсэн. Түүхий ажиллуулалт: `4 failed, 76 passed`
(`results/pytest-ai2-raw.txt`).

## Prompt 2 — хамралтаар давтах (≈ 19:30–19:40, ижил чатад)

```
Таны бичсэн тестүүдийг ажиллуулсан (pytest 8.4.2, pytest-cov, branch coverage):

Name      Stmts   Miss Branch BrPart  Cover   Missing
calc.py      39      0     30      0   100%
4 failed, 76 passed

FAILED test_total_score_rejects_invalid_components[lab-above-max] - Failed: DID NOT RAISE <class 'ValueError'>
FAILED test_total_score_rejects_invalid_components[lab-50-invalid] - Failed: DID NOT RAISE <class 'ValueError'>
FAILED test_total_score_rejects_invalid_components[lab-invalid-total-101] - Failed: DID NOT RAISE <class 'ValueError'>
FAILED test_total_score_rejects_invalid_components[lab-invalid-total-110] - Failed: DID NOT RAISE <class 'ValueError'>

1) Унасан тестүүдийг docstring-ийн спецификацитай тулгаж хариул: тест буруу юу, код буруу юу? 1-2 өгүүлбэрээр.
2) Missing багана хоосон (Line 39/39, Branch 30/30). Гэхдээ спецификацийн аль заалтыг таны тестүүд хараахан шалгаагүй вэ? Тэдгээрийг шалгах ЗӨВХӨН ШИНЭ тестүүдийг бич (өмнөхөө давтахгүй), "import calc"-тай.
```

**Хариуны тайлбар хэсэг (үгчлэн):**

> 1. Унасан тестүүдийн дүгнэлт
> Тестүүд зөв, код буруу. Docstring-д лабораторийн оноо 0–40 байх ёстой гэж заасан боловч
> `total_score()` функц `lab > 50` гэж шалгаж байгаа тул 40-өөс их, 50 хүртэлх оноог буруу
> зөвшөөрч байна.
>
> 2. Шалгалт дутуу байгаа заалтууд
> 100% line болон branch coverage нь спецификацийг бүрэн шалгасан гэсэн үг биш.
> * Инвариант: `total_score()`-ийн буцаах утга үргэлж 0–100 хооронд байх ёстой. Өмнөх тестүүд
>   үүнийг зөвхөн сонгосон хүчинтэй оролтуудад шалгасан.
> * Тоон мужийн хязгаарлалт: `NaN`, эерэг болон сөрөг хязгааргүй утгуудыг шалгаагүй. `NaN`-ийг
>   зөвшөөрөгдсөн тоон мужид багтахгүй гэж үзэв.

**Хариуны код:** 41 шинэ тест — `test_calc.py`-ийн «Давталт 1» хэсэгт нэмсэн. Давталтын түүхий
ажиллуулалт: `18 failed, 99 passed, 4 xfailed` (`results/pytest-ai2-iter-raw.txt`).
Ангилал ба засвар: README, Хэсэг C.
