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

Хамрагдаагүй цорын ганц мөр нь 53 (`scholarship`-ийн `return 70`): 60 секундэд Pynguin `gpa >= 3.4`, `credits >= 12` боловч 100-ийн нөхцөл (`gpa >= 3.8` ба `credits >= 15`) биелэхгүй оролтыг олоогүй.

### Үүссэн тестүүдийн ажиглалт

```python
def test_1():
    var_70 = 3.0
    var_71 = calc_.total_score(att=True, lab=3.8, quiz1=3.8, quiz2=var_70, exam=False)
    assert var_71 == pytest.approx(11.6, abs=0.01, rel=0.01)
```

Assertion нь спекээс гаргасан хүлээгдэх утга биш, функцийн одоогийн буцаасан утгыг (11.6) тэмдэглэсэн regression assertion. `att=True`, `exam=False` гэх мэт bool-ийг тоо болгон дамжуулж, `var_70`, `var_71` гэх утгагүй нэр өгсөн; тест юуг шалгах зорилготойг хэлэхгүй.

```python
def test_22():
    var_70 = 8.153161643857453
    var_119 = calc_.total_score(
        att=var_70, lab=var_70, quiz1=var_70, quiz2=False, exam=var_70
    )
    assert var_119 == pytest.approx(32.612646575429814, abs=0.01, rel=0.01)
    var_120 = calc_.scholarship(gpa_val=3.8, credits=var_119, has_violation=False)
    assert var_120 == 100
```

`total_score`-ийн гаралтыг `scholarship`-ийн `credits` болгон дамжуулсан. Хүн хэзээ ч ийм дараалал бичихгүй, гэхдээ хайлтад энэ нь `credits >= 15` салааг хамрах "хамгийн богино зам" болсон.

```python
def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1416.22,
            lab=50,
            quiz1=(),
            quiz2=complex(-1151.88, -745.491921),
            exam={"Дүнгүй голч бодох боломжгүй": "9TNuK@b"},
        )
```

`lab=50` нь кодын тогтмол (`lab > 50`). Pynguin кодоос тогтмол утга авч ашигладаг. Гэвч `att=-1416.22` эхний шалгалтаар ValueError өгдөг тул lab-ын утга огт шалгагдаагүй; tuple, complex, dict гэх мэт утгагүй төрлүүд ч орсон. `pytest.raises(ValueError)` нь спекийн шаардлагаас биш, код ValueError шидсэнийг тэмдэглэснээс үүссэн.

Хүний бичсэн тесттэй харьцуулбал: хүн спекээс хүлээгдэх утгыг гаргаж, утга агуулгатай нэр, зааг утга (0, 40, 41 г.м.) сонгодог бол Pynguin зөвхөн салаа хамрах оролтыг хайж, гарсан үр дүнг нь баталдаг.

### `xfail(strict=True)` тест

```python
@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = calc_.gpa(scores=b"#E")
    assert var_0 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_1 = lambda *args, **kwargs: -447
    calc_.total_score(
        att=var_1, lab=var_0, quiz1={150.95, 679.49, 73}, quiz2=b"[\x0f", exam=var_0
    )
```

`att` нь lambda тул `att < 0` харьцуулалт `TypeError` шидэнэ. `ValueError`-ийг модуль өөрөө `raise` хийдэг тул Pynguin түүнийг хүлээгдэх exception гэж үзээд `pytest.raises(ValueError)` бичдэг; харин `TypeError` модулийн кодонд зарлагдаагүй, Python-ы runtime-аас гарсан тул энэ нь алдаа уу, буруу төрлийн оролт уу гэдгийг Pynguin шийдэж чадахгүй. Тиймээс "одоо энэ дуудалт exception шиддэг" гэдгийг `xfail(strict=True)`-ээр тэмдэглэсэн. Энэ нь алдаа олсон гэсэн үг биш: спек зөвхөн тоон оролтыг тодорхойлдог. (`gpa(b"#E")` нь bytes-ийг 35, 69 гэсэн тоо болгон давтаж F, D → 0.5 гэж бодсон.)

### Pynguin нуугдсан алдааг олсон уу?

Үгүй. Pynguin-ий oracle нь код өөрөө: assertion бүр одоогийн зан төлөвийг тэмдэглэдэг тул "буруу" гэж хэлэх боломжгүй. Lab 41-50 мужид, бусад талбар хүчинтэй байхаар `total_score` дуудсан тест үүсээгүй тул алдаатай зан төлөвийг "зөв" гэж баталсан тест ч гараагүй; ийм оролт олдсон бол Pynguin `assert var == 105` маягаар алдааг шууд баталгаажуулах байсан. Branch distance ба кодоос авсан тогтмолууд хайлтыг кодын `lab > 50` нөхцөлийн 50 руу чиглүүлдэг (`test_6`-ийн `lab=50`, `test_18`-ийн `lab=136`), спекийн 40-ийг мэдэх боломжгүй.

Хамралт 97.4% / 96.7% байгаа нь 39 мөрийн 38 нь ажилласан гэсэн үг, зөв ажилласан гэсэн үг биш: алдаатай мөр 62 (`if lab < 0 or lab > 50:`) хоёр салаагаараа бүрэн хамрагдсан ч алдаа илрээгүй. Хамралт кодыг АЖИЛЛУУЛСАН эсэхийг хэмждэг, assertion-ий хүчийг (oracle) хэмждэггүй (Лекц 9, 11).

## Хэсэг B: Hypothesis

Шинж чанарууд: [`tests_hypothesis/test_properties.py`](tests_hypothesis/test_properties.py)

| Тест | Төрөл | Шинж чанар |
| --- | --- | --- |
| `test_letter_grade_output_set` | Гаралтын олонлог | 0-100 float оноонд үр дүн {A, B, C, D, F}-ийн нэг |
| `test_letter_grade_error_contract` | Алдааны гэрээ | 0-ээс бага эсвэл 100-аас их оноо → ValueError |
| `test_gpa_error_contract` | Алдааны гэрээ | хоосон жагсаалт эсвэл 0-100-аас гадуур оноотой жагсаалт → ValueError |
| `test_gpa_range` | Муж / инвариант | `0 <= gpa(scores) <= 4` |
| `test_gpa_metamorphic` | Метаморф | `gpa([x]*n) == gpa([x])`; жагсаалтыг эргүүлэхэд gpa өөрчлөгдөхгүй |
| `test_scholarship_monotonic_in_gpa` | Монотон | credits тогтмол, зөрчилгүй үед gpa өсөхөд тэтгэлэг буурахгүй |
| `test_scholarship_violation_and_output_set` | Инвариант, гаралтын олонлог | зөрчилтэй бол 0; үр дүн {0, 50, 70, 100}-ийн нэг |
| `test_scholarship_error_contract` | Алдааны гэрээ | gpa < 0, gpa > 4 эсвэл credits < 0 → ValueError |
| `test_total_score_range_and_sum` | Муж / инвариант | спекийн мужид үр дүн = талбаруудын нийлбэр ба 0-100 |
| `test_total_score_error_contract_{att,lab,quiz1,quiz2,exam}`, `test_total_score_error_contract_lab_below_zero` | Алдааны гэрээ (талбар бүр) | НЭГ талбарыг спекийн мужаас гадуур (доод ба дээд талд), бусдыг мужид нь үүсгэхэд → ValueError |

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

Спекийн дагуу лаб 0-40 бөгөөд "гадуур бол ValueError", гэтэл `total_score(0, 41, 0, 0, 0)` ValueError өгөлгүй 41 буцаадаг: код лабын дээд заагийг 40 биш 50 гэж шалгадаг. Үр дүнд нь lab 41-50 үед бусад талбар дээд утгатай байхад "Буцаах утга ҮРГЭЛЖ 0-100" гэдэг ч зөрчигдөнө: `total_score(10, 50, 10, 10, 30)` нь 110 буцаадаг ([`results/pytest-ai1-raw.txt`](results/pytest-ai1-raw.txt)-д `assert 110 <= 100`). Hypothesis сөрөг жишээг хамгийн жижиг хэлбэрт нь хумьсан: lab-ын хамгийн бага буруу утга 41, бусад талбар нь алдаанд нөлөөгүй гэж тэмдэглэсэн.

`test_total_score_range_and_sum` (0-100 шинж) ногоон хэвээр үлдсэн: энэ шинж зөвхөн спекийн мужид оролт үүсгэдэг тул lab 41-50-д хэзээ ч хүрдэггүй. Шинж ногоон байгаа нь алдаагүйн баталгаа биш; алдааг талбар бүрийн алдааны гэрээг спекийн мужаас ӨРГӨН оролтоор шалгасан тест л олсон.

Сөрөг жишээг `@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)` + `@pytest.mark.xfail(strict=True)`-ээр тогтоосон.

Олдсон жишээ зөвхөн `.hypothesis/` (gitignore-д) хавтсанд хадгалагддаг тул clone дээр санамсаргүй үүсгэлт түүнийг дахин олохгүй байж болно; `@example` үргэлж ажилладаг тул xfail тогтвортой, алдаа засагдвал XPASS болж `strict=True` тестийг улаан болгоно.

Эхний хамралтын хэмжилтэд 41 (`gpa([])`-ийн ValueError) ба 63 (лабын `raise`) мөрүүд хамрагдаагүй байсан: xfail болсон lab тестийг Hypothesis бүтэлгүйтсэн `@example` дээр зогсоодог тул lab < 0 зам огт ажиллаагүй. Иймд `test_gpa_error_contract` ба `test_total_score_error_contract_lab_below_zero`-г нэмсэн (13 → 15 тест).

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
| `test_total_score_accepts_exactly_spec_range[lab]` (давталт) | `AssertionError: lab (спец 0-40): спецификацийн эсрэг хариу өгсөн утгууд [40.5, 41.0, 41.5, 42.0, 42.5, 43.0, 43.5, 44.0, 44.5, 45.0, 45.5, 46.0, 46.5, 47.0, 47.5, 48.0, 48.5, 49.0, 49.5, 50.0]` | Код | `xfail(strict=True)` |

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

### AI нуугдсан алдааг олсон уу?

Тийм, хоёр AI хоёулаа эхний prompt-оор олсон: Claude 5 тест (lab = 40.01, 41, 50 ба 0-100 инвариантын 101, 110), ChatGPT 2 тест (lab = 40.01, 50). Хоёулаа хариултдаа код lab-ыг 50 хүртэл зөвшөөрдөг, спек 0-40 гэж өөрсдөө дурдсан. Давталтад Claude-ийн lab-ыг -5-аас 80 хүртэл 0.5 алхмаар шалгасан тест дахин олсон. Харин ChatGPT давталтын тестүүдээ өөрийн орчинд `calc.py` дээр ажиллуулж "37 passed" гэж мэдээлсэн бөгөөд бүрэлдэхүүн бүрийн мужийн яг гаднах float-ийг шалгах тестэд бүх заагийг оруулсан ч зөвхөн lab-ын дээд зааг 40-ийг оруулаагүй. Алдааг илрүүлэх цорын ганц тохиолдол яг орхигдсон нь LLM одоогийн кодын зан төлөвт тааруулах эрсдэлийг харуулж байна.

Унасан тест бүр кодын алдаанаас болсон; AI-ийн hallucination-аас болж унасан тест гараагүй. Спекэд тодорхойлогдоогүй, гэхдээ ногоон хоёр зүйл байсан: Claude-ийн давталтын тестүүд алдааны мессежийн одоогийн бичвэрийг бэхэлсэн, ChatGPT-ийн `test_scholarship_validates_inputs_before_applying_violation_override` нь зөрчлөөс өмнө оролтыг шалгах дарааллыг тааварласан. Эдгээрийг хэвээр үлдээсэн.

Спецификаци өгсөн үед л олох боломжтой: спекгүй бол AI-д байгаа цорын ганц oracle нь код (`lab > 50`) тул тэр "lab <= 50 хүчинтэй" гэж үзээд `total_score(10, 50, 10, 10, 30) == 110` маягаар алдааг Pynguin шиг "зөв" гэж батлах байсан. Docstring-ийн "лаб 0-40", "ҮРГЭЛЖ 0-100" нь кодоос хараат бус oracle болж lab = 41-ийг буруу гэж хэлэх үндэс өгсөн.

Давталтын өмнө хоёр багцын Missing багана хоосон (100% / 100%) байсан тул Prompt 2-оор хамрагдаагүй мөр биш, амьд үлдэж болох мутантуудыг алах тест хүссэн. 72 (Claude), 37 (ChatGPT) тест нэмэгдсэн ч хамралт 100% / 100% хэвээр: хамралт аль хэдийн дүүрсэн тул цаашид сайжруулалтыг хэмжиж, чиглүүлж чадахгүй болсон.

## Харьцуулалт

[`results/covpct-summary.txt`](results/covpct-summary.txt) (давталтын дараах тоо):

```
results/cov-pynguin.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
results/cov-ai1-after.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
results/cov-ai2-after.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

| Арга | Тест | Line % | Branch % | Нуугдсан алдааг олсон уу? |
| --- | --- | --- | --- | --- |
| Pynguin | 24 passed, 1 xfailed | 97.4 | 96.7 | Үгүй |
| Hypothesis | 14 passed, 1 xfailed | 100.0 | 100.0 | Тийм: хумисан сөрөг жишээ `lab=41` |
| AI 1 (Claude Opus 5.5) | 313 passed, 6 xfailed | 100.0 | 100.0 | Тийм: 6 тест |
| AI 2 (ChatGPT, Instant + Think) | 99 passed, 2 xfailed | 100.0 | 100.0 | Тийм: 2 тест |

## Дүгнэлт

Pynguin 60 секундэд 97.4% мөр, 96.7% салааны хамралтад хүрсэн ч oracle нь одоогийн код учраас алдааг олоогүй. Hypothesis спекээс гаргасан шинж чанараар алдааг олж, хамгийн жижиг сөрөг жишээг (`lab=41`) гаргасан. Гэхдээ зөвхөн спекийн мужаас гадуурх оролт үүсгэсэн тест л олсон; хүчинтэй мужийн 0-100 шинж ногоон үлдсэн. Хоёр LLM спекийг уншиж алдааг эхний prompt-оор олсон бөгөөд тестүүд нь уншигдахуйц байсан. Гэвч ChatGPT давталтын тестээ алдаатай код дээр ногоон болгож, lab-ын дээд заагийг орхигдуулсан тул LLM-ийн гаралтыг хүн заавал хянах ёстой. Дөрвөн аргын хамралт 96.7-100% боловч алдаа олсон эсэх нь ялгаатай: хамралт код ажилласныг л харуулна, зөв ажилласныг биш (Лекц 9). Тестийн алдаа илрүүлэх чадварыг mutation score хэмждэг (Лекц 11); манай давталтад хамралт 100%-д тогтсон тул чиглүүлэгч болж чадаагүй. Иймд Pynguin-ийг хуучин кодын regression хамгаалалтад, Hypothesis-ийг спек тодорхой validator-т, LLM-ийг хүний хяналттай хурдан unit тестэд ашиглах бөгөөд хамгийн сайн нь эдгээрийн хослол.
