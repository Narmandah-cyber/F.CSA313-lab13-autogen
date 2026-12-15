#!/usr/bin/env bash
# Лаб 13 — Хэсэг B туршилт: Hypothesis нуугдсан алдааг ХЭДЭН УДААГИЙН ажиллуулалтаас
# хэд дээр нь олж байгааг тохиргоо (жишээний тоо) бүрээр хэмжинэ.
#
# Ажиллуулалт бүрийн өмнө .hypothesis/ мэдээллийн санг УСТГАНА — эс бөгөөс өмнө
# олдсон сөрөг жишээг Hypothesis дахин тоглуулж, «олсон» мэт харагдана.
#
# АНХААР: Энэ хэмжилт зөвхөн B1 үе шатанд (commit "B1") утгатай. B2-т P8, P9-д
# @example + xfail(strict=True) нэмэгдсэний дараа тэр тестүүд ҮРГЭЛЖ xfail болж
# pytest 0 кодоор гарах тул энэ скрипт «олоогүй» гэж тоолно. B1-ийн хэмжилтийн
# үр дүн: results/hypothesis-detection-rate.txt
#
# Хэрэглээ:  ./hypothesis-detection-rate.sh [ажиллуулалтын тоо]   (анхдагч 20)

set -u
N="${1:-20}"
cd "$(dirname "$0")"

for PROFILE in default thorough; do
  for TEST in test_p8_total_score_error_contract test_p9_total_score_always_between_0_and_100; do
    found=0
    for ((i = 1; i <= N; i++)); do
      rm -rf .hypothesis
      if ! pytest "tests_hypothesis/test_properties.py::$TEST" -q -p no:cacheprovider \
            --hypothesis-profile="$PROFILE" >/dev/null 2>&1; then
        found=$((found + 1))
      fi
    done
    printf '%-9s %-48s олсон: %2d / %d\n' "$PROFILE" "$TEST" "$found" "$N"
  done
done
rm -rf .hypothesis
