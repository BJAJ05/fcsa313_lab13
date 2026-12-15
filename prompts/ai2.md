# AI 2: ChatGPT

- AI: ChatGPT (Free Tier)
- Загвар: "Instant", "Think" горим идэвхтэй (`/model` командад зөвхөн "Instant" сонголт гарсан; яг ямар хувилбар болохыг UI харуулаагүй)
- Огноо: 2026-12-15

## Prompt 1

````
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Тестүүдийг test_calc.py нэртэй файлд, `import calc` ашиглан бич.

calc.py:

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```
````

Хариу: [`tests_ai2/test_calc.py`](../tests_ai2/test_calc.py) (64 тест, parametrize). Хариултын тайлбарт ChatGPT `lab`-ын дээд хязгаар спекийн дагуу 40 байх ёстой боловч кодод 50 гэж бичигдсэн, үүнийг илрүүлэх тестүүд нэмсэн гэж бичсэн (тестийн файлд ч мөн тайлбартай). Мөн `calc.py`-г файлаар өгөөгүй тул pytest-ээр ажиллуулж баталгаажуулаагүй гэж дурдсан.

## Prompt 2 (хамралтаар давталт)

````
Тестүүдийг ажиллуулж хамралтыг хэмжихэд (`pytest --cov=calc --cov-branch --cov-report=term-missing`):

```
Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%
-----------------------------------------------------
TOTAL        39      0     30      0   100%
```

Missing багана хоосон (Line 100%, Branch 100%). Гэхдээ 100% хамралт нь алдаа бүрийг илрүүлнэ гэсэн үг биш. Харьцуулах оператор солих, тогтмол утга өөрчлөх зэрэг мутантууд амьд үлдэж болно. Ийм мутантуудыг алах нэмэлт тестүүдийг шинэ `test_calc_iter.py` файлд бич (`import calc` ашигла). Одоо байгаа тестүүдийг давтахгүй.
````

Хариу: [`tests_ai2/test_calc_iter.py`](../tests_ai2/test_calc_iter.py) (37 тест). ChatGPT файлыг өгсөн `calc.py` дээр өөрийн түр орчинд ажиллуулж "37 passed" гэж мэдээлсэн. Нэмсэн тестүүд: зааг бүрийн ойролцоох нарийн float утгууд, `math.nextafter`, давхардсан дүнтэй gpa, тэтгэлгийн босго, зөрчилтэй үеийн буруу оролт, бутархай оноо. `math.nextafter`-ээр бүрэлдэхүүн бүрийн мужийн яг гаднах утгыг шалгах тестэд бүх заагийг оруулсан ч зөвхөн lab-ын дээд зааг (40)-ыг оруулаагүй (lab-д зөвхөн доод зааг 0 байгаа).
