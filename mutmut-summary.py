"""mutmut-compare.sh-ийн гаралтаас (results/mutmut-<багц>.txt) нэгдсэн хүснэгт гаргана.

Мессеж-мутант = зөвхөн `raise ValueError(...)`-ийн мессежийг өөрчилсөн мутант. Спецификацид
зөвхөн «ValueError» гэж бичсэн, мессежийг заагаагүй тул спецификацаас бичсэн ямар ч тест
эдгээрийг алах үндэслэлгүй. Логик score = алагдсан / (нийт - мессеж-мутант).
"""
import re

SUITES = ["tests_pynguin", "tests_hypothesis", "tests_ai1", "tests_ai2"]
PROGRESS = re.compile(r"(\d+)/(\d+)\s+🎉 (\d+) 🫥 (\d+)\s+⏰ (\d+)\s+🤔 (\d+)\s+🙁 (\d+)\s+🔇 (\d+)")

print("Мессеж-мутант = зөвхөн ValueError-ийн мессежийг өөрчилсөн мутант (спецификацид мессеж заагаагүй).")
print("Логик score = алагдсан / (нийт - мессеж-мутант).\n")
print(f"{'Багц':<18}{'Нийт':>6}{'Алагдсан':>10}{'Амьд':>7}{'Score':>9}"
      f"{'Амьд мессеж':>13}{'Амьд логик':>12}{'Логик score':>13}")
for s in SUITES:
    txt = open(f"results/mutmut-{s}.txt", encoding="utf-8").read()
    _, total, killed, _, timeout, _, survived, _ = map(int, PROGRESS.findall(txt)[-1])
    shown = txt.split("=== алагдаагүй мутант бүрийн өөрчлөлт")[1]
    blocks = re.split(r"(?m)^--- calc\.x_", shown)[1:]
    msg = sum(1 for b in blocks if re.search(r"(?m)^\+\s+raise ValueError\(", b))
    dead = killed + timeout
    print(f"{s:<18}{total:>6}{dead:>10}{survived:>7}{100 * dead / total:>8.1f}%"
          f"{msg:>13}{len(blocks) - msg:>12}{100 * dead / (total - msg):>12.1f}%")
