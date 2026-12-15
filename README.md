# Лаб 13 - B232270068 А.Баяржавхлан

## Туршилтын орчин

```
$ python3 --version; pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
Python 3.12.3
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## Хэсэг A: Pynguin

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

Үр дүн ([`results/pytest-pynguin.txt`](results/pytest-pynguin.txt), [`results/cov-pynguin.json`](results/cov-pynguin.json)):

```
24 passed, 1 xfailed
results/cov-pynguin.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
```

## Хэсэг B: Hypothesis

Шинж чанарууд: [`tests_hypothesis/test_properties.py`](tests_hypothesis/test_properties.py)

```bash
pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt
```

Үр дүн ([`results/hypothesis-bug.txt`](results/hypothesis-bug.txt)):

```
FAILED tests_hypothesis/test_properties.py::test_total_score_error_contract_lab
========================= 1 failed, 12 passed in 1.19s =========================
```

Сөрөг жишээ:

```
Failed: DID NOT RAISE <class 'ValueError'>
Failing test case: test_total_score_error_contract_lab(
    att=0,  # or any other generated value
    lab=41,
    quiz1=0,  # or any other generated value
    quiz2=0,  # or any other generated value
    exam=0,  # or any other generated value
)
```

Сөрөг жишээг `@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)` + `@pytest.mark.xfail(strict=True)`-ээр тогтоосон.

```bash
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json
```

Үр дүн ([`results/pytest-hypothesis.txt`](results/pytest-hypothesis.txt), [`results/cov-hypothesis.json`](results/cov-hypothesis.json)):

```
14 passed, 1 xfailed
results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

## Хэсэг C: LLM

Хоёр AI-д ижил prompt өгсөн: [`prompts/ai1.md`](prompts/ai1.md), [`prompts/ai2.md`](prompts/ai2.md). Prompt 1: анхны тестүүд (`test_calc.py`), Prompt 2: хамралтаар давталт (`test_calc_iter.py`).

### AI 1: Claude Opus 5.5

Тестүүд: [`tests_ai1/`](tests_ai1/)

Анхны ажиллуулалт ([`results/pytest-ai1-raw.txt`](results/pytest-ai1-raw.txt)): `5 failed, 242 passed`

Давталтын файлын анхны ажиллуулалт ([`results/pytest-ai1-iter-raw.txt`](results/pytest-ai1-iter-raw.txt)): `1 failed, 71 passed`

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
| --- | --- | --- | --- |
| `test_total_score_component_out_of_range_raises[lab-40.01]`, `[lab-41]`, `[lab-50]` | `Failed: DID NOT RAISE <class 'ValueError'>` | Код (`lab > 50`, спек 0-40) | `xfail(strict=True)` |
| `test_total_score_result_always_within_0_100[10-41-10-10-30]` | `assert 101 <= 100` | Код | `xfail(strict=True)` |
| `test_total_score_result_always_within_0_100[10-50-10-10-30]` | `assert 110 <= 100` | Код | `xfail(strict=True)` |
| `test_total_score_accepts_exactly_spec_range[lab]` (давталт) | `AssertionError: lab (спец 0-40): спецификацийн эсрэг хариу өгсөн утгууд [40.5, 41.0, ..., 50.0]` | Код | `xfail(strict=True)` |

| | Тест | Line % | Branch % |
| --- | --- | --- | --- |
| Давталтын өмнө ([`results/cov-ai1-before.json`](results/cov-ai1-before.json)) | 242 passed, 5 xfailed | 100.0 | 100.0 |
| Давталтын дараа ([`results/cov-ai1-after.json`](results/cov-ai1-after.json)) | 313 passed, 6 xfailed | 100.0 | 100.0 |

### AI 2: ChatGPT

Тестүүд: [`tests_ai2/`](tests_ai2/)

Анхны ажиллуулалт ([`results/pytest-ai2-raw.txt`](results/pytest-ai2-raw.txt)): `2 failed, 62 passed`

Давталтын файлын анхны ажиллуулалт ([`results/pytest-ai2-iter-raw.txt`](results/pytest-ai2-iter-raw.txt)): `37 passed`

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
| --- | --- | --- | --- |
| `test_total_score_rejects_out_of_range_components[parts3]` (`(0, 40.01, 0, 0, 0)`) | `Failed: DID NOT RAISE <class 'ValueError'>` | Код (`lab > 50`, спек 0-40) | `xfail(strict=True)` |
| `test_total_score_rejects_out_of_range_components[parts4]` (`(0, 50, 0, 0, 0)`) | `Failed: DID NOT RAISE <class 'ValueError'>` | Код | `xfail(strict=True)` |

| | Тест | Line % | Branch % |
| --- | --- | --- | --- |
| Давталтын өмнө ([`results/cov-ai2-before.json`](results/cov-ai2-before.json)) | 62 passed, 2 xfailed | 100.0 | 100.0 |
| Давталтын дараа ([`results/cov-ai2-after.json`](results/cov-ai2-after.json)) | 99 passed, 2 xfailed | 100.0 | 100.0 |
