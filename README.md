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
