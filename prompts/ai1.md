# AI 1

- Туслах: Cursor
- Загвар: Grok 4.7
- Огноо: 2026-12-11

## Prompt 1

Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Кодын `if` нөхцөлийг oracle болгож бүү хуул. Эхний ээлжинд `letter_grade`, `gpa`, `total_score`, мөн `scholarship`-ийн зөрчил ба 3.0-ийн шатыг хамруул.

Модулийн толгойн тайлбар:

```text
letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                     60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                     хоосон жагсаалтад ValueError.
scholarship(gpa_val, credits, has_violation):
                     зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                     gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                     gpa 0-4, credits 0+ гадуур бол ValueError.
total_score(att, lab, quiz1, quiz2, exam):
                     ирц 0-10, лаб 0-40, сорил тус бүр 0-10, шалгалт 0-30;
                     гадуур бол ValueError. Буцаах утга үргэлж 0-100.
```

## Prompt 2 (хамралтын давталт)

`pytest tests_ai1 --cov=calc --cov-branch --cov-report=term-missing` ажиллуулахад `calc.py`-ийн Missing багана эхний ээлжийн дараа `51, 53, 67` гэж гарсан. Эдгээр мөрийг хамарсан нэмэлт тест бич. `51` ба `53` нь `scholarship`-ийн 100 болон 70 хувь. `67` нь шалгалт 0–30-аас гадуурх `ValueError`. Өмнөх тестийг бүү устга, нуугдсан алдааг барьсан `xfail` тестийг бүү хас.
