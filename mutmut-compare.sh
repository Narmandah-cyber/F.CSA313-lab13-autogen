#!/usr/bin/env bash
# Лаб 13 — Нэмэлт даалгавар, Сонголт 1: mutmut-ээр дөрвөн тестийн багцын mutation score-ийг
# харьцуулна. mutmut 3.x-д --paths-to-mutate туг байхгүй тул pyproject.toml-ын
# [tool.mutmut] pytest_add_cli_args_test_selection мөрийг багц бүрд сольж ажиллуулна.
# Төгсгөлд нь pyproject.toml-ыг анхны байдалд буцаана.
#
# Гаралт: results/mutmut-<багц>.txt (багц тус бүр, алагдаагүй мутант бүрийн өөрчлөлттэй)
#         results/mutmut-summary.txt (нэгдсэн хүснэгт)
# Хэрэглээ: ./mutmut-compare.sh

set -u
cd "$(dirname "$0")"
cp pyproject.toml pyproject.toml.orig

set_suite() {
  python -c '
import re, sys
p = "pyproject.toml"
s = open(p, encoding="utf-8").read()
s = re.sub(r"(?m)^pytest_add_cli_args_test_selection = .*$",
           "pytest_add_cli_args_test_selection = [\"%s/\"]" % sys.argv[1], s)
open(p, "w", encoding="utf-8").write(s)
' "$1"
}

for S in tests_pynguin tests_hypothesis tests_ai1 tests_ai2; do
  rm -rf mutants .hypothesis
  set_suite "$S"
  OUT="results/mutmut-$S.txt"
  {
    echo "=== mutmut run — тестийн багц: $S/ ==="
    grep '^pytest_add_cli_args_test_selection' pyproject.toml
    mutmut run 2>&1 | tr '\r' '\n' | grep -v '^\s*$' | tail -4
    echo
    echo "=== mutmut results (алагдаагүй мутантууд) ==="
    mutmut results 2>&1
    echo
    echo "=== алагдаагүй мутант бүрийн өөрчлөлт (mutmut show) ==="
    for M in $(mutmut results 2>&1 | grep -oE 'calc\.x_[a-z_]+__mutmut_[0-9]+'); do
      echo "--- $M"
      mutmut show "$M" 2>&1 | grep -E '^[-+] ' | grep -vE '^(\+\+\+|---)'
    done
  } > "$OUT"
  echo "$S -> $OUT"
done

mv pyproject.toml.orig pyproject.toml
rm -rf mutants .hypothesis

python mutmut-summary.py | tee results/mutmut-summary.txt
