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
