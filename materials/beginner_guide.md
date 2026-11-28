# AI Bio 실습: 입력 → 공개 예측 조회 → 실험 질문

## 이 실습에서 배우는 것

단백질과 아미노산 치환을 입력하고, 공개된 AI 예측을 표로 정리한 뒤, **어떤 세포모델을 비교하고 무엇을 측정할지** 설명합니다. 핵심 함수인 `annotate_variants`의 입력과 출력을 이해하는 것이 이 실습의 목표입니다.

> **“This function checks the variants and retrieves released predictions to support an experimental comparison.”**

이 실습은 AlphaFold나 AlphaMissense 모델을 새로 실행하거나 학습하지 않습니다. 이미 공개된 AlphaMissense 점수와 야생형 AlphaFold 모델의 pLDDT를 조회하고, 입력을 검사하고, 결과를 정리하는 Python 자동화입니다. AI가 만든 정보와 그 정보를 정리하는 코드는 구분해야 합니다.

## 1. 설치 없이 Notebook 열기

1. 웹사이트에서 **ai_bio_variant_practical.ipynb**를 다운로드합니다.
2. [Google Colab](https://colab.research.google.com/)을 열고 필요한 경우 본인 Google 계정으로 로그인합니다.
3. **File → Upload notebook**에서 다운로드한 `.ipynb`를 선택합니다.
4. **Runtime → Run all**을 선택하거나, 코드 셀 왼쪽의 실행 버튼을 위에서부터 누릅니다.
5. 첫 준비 셀은 접혀 있습니다. 이 셀도 실행해야 합니다. 다음 입력 셀과 결과 표를 확인합니다.

Windows에서 `.ipynb`를 더블클릭하면 연결 프로그램이 없거나 JSON 문서처럼 보일 수 있습니다. 파일 자체가 손상됐다는 뜻은 아닙니다. `.ipynb.txt`로 저장하지 말고, Colab에 `.ipynb` 그대로 업로드하세요. HTML 결과 파일은 저장된 결과를 읽는 용도이고 Python이 실행되지는 않습니다.

준비된 p53·KRAS 데이터와 Python 소스가 Notebook에 포함되어 있어 별도 파일 업로드, API 키, GPU가 필요 없습니다. Colab 화면을 이용하려면 인터넷이 필요합니다. 다른 단백질의 데이터를 처음 받을 때도 인터넷이 필요합니다.

## 2. 바꿀 입력은 두 가지

```python
accession = "P04637"
variants = ["R175H", "R248W", "G245S", "S96A", "S96H"]
```

| 입력 | 뜻 | 주의점 |
|---|---|---|
| `accession` | 인간 단백질의 canonical UniProt accession | p53은 `P04637`, 준비된 KRAS는 `P01116`. `TP53` 같은 유전자 이름은 입력하지 않습니다. |
| `variants` | 비교할 단일 아미노산 치환 목록 | `R175H`는 175번의 원래 아미노산 R을 H로 바꾼다는 뜻입니다. 기준 서열의 잔기와 맞아야 합니다. |

공백과 소문자는 정리합니다. 위치가 서열 길이를 넘거나 원래 아미노산이 다르면 계산을 멈추고 원인을 알려줍니다. 예를 들어 p53 `S175H`는 기준 서열의 175번이 R이므로 거절됩니다. 동일 변이의 중복 입력도 거절됩니다.

## 3. 알아야 할 함수는 하나

```python
rows = annotate_variants(accession, variants, data_dir=data_dir)
```

`annotate_variants`의 역할은 세 단계입니다.

1. 단백질 번호와 변이 표기가 기준 서열에 맞는지 확인합니다.
2. 저장된 공식 데이터에서 해당 변이의 AlphaMissense 예측과 야생형 잔기의 pLDDT를 찾습니다.
3. 입력 순서를 유지한 결과 표를 돌려줍니다.

`download_snapshot`은 공개 파일을 받는 데이터 준비용 함수이고, 표를 그리는 함수는 화면 표시용입니다. 이 실습에서는 각 함수가 입력·처리·출력 중 어떤 역할을 맡는지 구분해 보세요. 전체 소스는 [stemcell_ai_beginner.py](stemcell_ai_beginner.py)에 공개합니다.

## 4. 결과 표를 해석하기

| 열 | 말해주는 것 | 여기서 알 수 없는 것 |
|---|---|---|
| AlphaMissense | 해당 missense 변이의 예측 pathogenicity 점수 | 줄기세포 증식률, 분화능, DNA 결합력, 편집 효율의 직접 측정값 |
| Source class | 원본 데이터의 `LPath`, `Amb`, `LBen` 분류 | 해당 실험에서의 확정된 기능 또는 임상 진단 |
| WT pLDDT | 야생형 구조에서 해당 잔기 위치의 국소 신뢰도 | 돌연변이 단백질의 안정성, 야생형과 변이체의 구조 차이 |

점수가 높다는 이유만으로 가장 강한 줄기세포 표현형이라고 말할 수 없습니다. pLDDT는 AlphaMissense 점수에 더하지 않고, 원본 분류를 바꾸는 데 사용하지도 않습니다. 없는 데이터는 `unavailable` 또는 빈 CSV 칸으로 남깁니다. 0으로 채우지 않습니다.

p53 예시에서 R175H·R248W·G245S의 원본 분류는 모두 `LPath`입니다. 작은 점수 차이로 세 변이의 표현형 순위를 정하지 않습니다. S96A·S96H는 예측 분류를 보여주는 예시이며, 기능 검증된 정상 대조군이 아닙니다. 실제 연구에서는 WT 또는 적절한 유전자형 대조군과 독립적인 클론을 준비하고, 대립유전자 상태를 확인해야 합니다.

**결정 질문:** “점수가 가장 높은 것은?”에서 끝내지 말고, “서로 다른 기전을 비교하기에 유용한 두 모델은 무엇이고, 기능을 어떻게 검증할 것인가?”로 연결합니다.

## 5. 다른 단백질로 바꾸기

준비된 두 번째 예시는 KRAS입니다. 입력 셀만 다음처럼 바꾸고 이후 셀을 다시 실행합니다.

```python
accession = "P01116"
variants = ["G12C", "G12D", "G13D", "Q61H"]
```

이 데이터의 canonical KRAS 서열은 189 aa입니다. `P01116-2` 같은 isoform ID와 혼용하지 않습니다. 예시 네 변이의 원본 분류는 모두 `LPath`입니다. 이 예시 역시 점수만으로 임상적·생물학적 우열을 정하는 문제가 아닙니다.

관심 있는 다른 단백질도 선택할 수 있습니다. **인간 canonical UniProt accession에 대해 하나의 완전한 AFDB 모델과 AlphaMissense 데이터가 제공되는 경우**에 한합니다. 입력을 바꾸면 실행 셀이 공식 AFDB에서 필요한 파일을 받습니다. 기존에 저장한 스냅샷은 재사용하므로 수업 중 데이터가 조용히 바뀌지 않습니다.

이 버전은 isoform, indel, frameshift, stop-gain, 비인간 단백질, 여러 조각으로 나뉜 모델, 예측 자료가 없는 단백질을 지원하지 않습니다. 다른 단백질을 시도했는데 지원되지 않으면 이유를 기록하고, 수업용 대안으로 KRAS를 사용하세요. KRAS와 p53 이외의 모든 단백질에 대해 실행을 검증했다는 의미는 아닙니다.

## 6. 과제

1. 관심 있는 인간 단백질을 하나 선택하고, 선택 이유와 canonical accession을 기록합니다. KRAS를 사용해도 됩니다.
2. 문헌 또는 공식 변이 자료를 보고 비교할 missense 변이 3–5개를 선택합니다. 출처를 적습니다.
3. Notebook을 실행하고, 변이 목록을 한 번 바꾸어 결과의 변화를 확인합니다.
4. CSV와 100단어 분량의 영어 해석을 제출합니다. 해석에는 비교할 두 모델, 필요한 대조군, 측정할 기능, 이 예측으로 판단할 수 없는 점 하나를 포함합니다.

평가는 모델이 만든 점수를 외우는 능력이 아니라 **입력의 타당성, 예측의 올바른 해석, 검증 실험의 논리**를 중심으로 합니다.

## 7. 학습해야 할 Python 표기

| 표기 | 읽는 법 | 이 실습에서의 역할 |
|---|---|---|
| `=` | 오른쪽 값을 왼쪽 이름에 저장 | `accession`에 단백질 번호 저장 |
| `"R175H"` | 문자열, 즉 글자 데이터 | 변이 표기 |
| `["R175H", "R248W"]` | 여러 값을 담은 목록 | 비교할 변이 집합 |
| `annotate_variants(...)` | 함수 호출 | 정해진 순서의 입력 확인과 조회 실행 |
| `data_dir=data_dir` | 함수에 데이터 폴더 위치 전달 | 계산할 파일이 어디 있는지 지정 |
| `rows` | 결과 표의 행들이 저장된 이름 | 출력과 CSV 저장에 사용 |
| `save_csv(rows, ...)` | 결과를 CSV로 저장 | 과제 제출·재현을 위한 표 내보내기 |

실습 결과를 해석할 때는 다음처럼 계산의 범위를 정확히 설명하세요.

> “The AI predictions come from released models. The Python workflow validates the inputs and organizes those predictions for an experimental decision. Biological validation requires controlled cell models and functional assays.”

이 코드의 재실행 확인과 입력 검사는 계산 재현성에 대한 확인입니다. 새로운 세포 표현형 예측 모델을 학습하거나 교차검증했다는 뜻은 아닙니다.

## 공식 자료

- [Google Colab FAQ: 기존 Notebook 업로드](https://research.google.com/colaboratory/faq.html?hl=en)
- [Jupyter Notebook 문서](https://jupyter-notebook.readthedocs.io/en/stable/notebook.html)
- [AlphaFold Database: p53 P04637](https://alphafold.ebi.ac.uk/entry/P04637)
- [AlphaFold Database: KRAS P01116](https://alphafold.ebi.ac.uk/entry/P01116)
- [EMBL-EBI: AlphaMissense 점수 해석](https://www.ebi.ac.uk/training/online/courses/alphafold/classifying-the-effects-of-missense-variants-using-alphamissense/understanding-pathogenicity-scores-from-alphamissense/)

각 데이터 폴더의 `source_manifest.json`은 다운로드 URL, 수집 시각, SHA-256 해시를 기록합니다. 핵심 함수는 사용 파일의 해시를 확인하며, p53·KRAS 원본 스냅샷은 전체 ZIP에도 포함되어 있습니다. 표에 사용한 pLDDT는 공식 confidence JSON에서 가져옵니다. 이 간단한 수업 코드는 PDB 좌표를 사용해 결합력을 계산하지 않습니다.

## 출처 표시와 이용 조건

AlphaFold Database는 Google DeepMind와 EMBL-EBI가 제공하며, AlphaFold·AlphaMissense 예측 데이터는 공식 배포처에서 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 조건으로 공개합니다. 재사용할 때 출처·라이선스 링크와 변경 내용을 함께 표시하세요. 이 자료에서는 원본 예측값과 분류를 선택해 표로 정리했습니다.

- Jumper J. et al., *Nature* (2021): [AlphaFold 논문](https://doi.org/10.1038/s41586-021-03819-2)
- Cheng J. et al., *Science* (2023): [AlphaMissense 논문](https://doi.org/10.1126/science.adg7492)
- [이 자료의 전체 출처·이용 조건](SOURCES_AND_TERMS.md)
