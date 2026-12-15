"""Hypothesis-ийн тохиргооны профайлууд.

  pytest tests_hypothesis                               -> default  (100 жишээ / шинж чанар)
  pytest tests_hypothesis --hypothesis-profile=thorough -> thorough (1000 жишээ / шинж чанар)

Нуугдсан алдааг илрүүлэх давтамж жишээний тооноос хэрхэн хамаарахыг
hypothesis-detection-rate.sh хэмждэг (README, Хэсэг B).
"""

from hypothesis import settings

settings.register_profile("default", max_examples=100)
settings.register_profile("thorough", max_examples=1000)
settings.load_profile("default")
