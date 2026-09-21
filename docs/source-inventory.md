# Source Inventory

> **5단계 갱신**: `original/source-snapshot/`(아래 표에서 "현재 작업본 위치"가 그 경로였던 행들)는 Public candidate 작업 사본에서 **제거되었다.** 원본 폴더에는 그대로 보존되어 있다. 행 자체는 역사적 기록으로 삭제하지 않고, "공개 상태" 열에 제거 사실을 반영했다.

| 파일/컴포넌트 | actual source 존재 | report source 존재 | 최종판 여부 | 현재 작업본 위치 | provenance | 공개 상태 |
|---|---|---|---|---|---|---|
| app.py (초기) | ✅(원본 폴더에만) | - | ❌ 이전 버전 | ~~`original/source-snapshot/app.py`~~ (5단계에서 candidate 제거) | 실제 2025 원본 | **candidate 제외** |
| app.py (최종) | ❌ | ✅ | ✅ | `restored-from-report/webapp/app.py` | 문서 원문 복원 | 공개 가능 |
| templates/index.html (초기) | ✅(원본 폴더에만) | - | ❌ 이전 버전 | ~~`original/source-snapshot/templates/index.html`~~ (5단계에서 candidate 제거) | 실제 2025 원본 | **candidate 제외** |
| templates/index.html (최종) | ❌ | ✅ | ✅ | `restored-from-report/webapp/templates/index.html` | 문서 원문 복원 | 공개 가능 |
| utils/preprocess.py (초기) | ✅(원본 폴더에만) | - | ❌ | ~~`original/source-snapshot/utils/preprocess.py`~~ (5단계에서 candidate 제거) | 실제 2025 원본 | **candidate 제외** |
| utils/preprocess.py (최종) | ❌ | ✅ | △ (최종본이나 초기본보다 기능 단순함, §36 참고) | `restored-from-report/webapp/utils/preprocess.py` | 문서 원문 복원 | 공개 가능 |
| utils/gradcam.py, guided_backprop.py, guided_gradcam.py (초기) | ✅(원본 폴더에만) | - | ❌ | ~~`original/source-snapshot/utils/*.py`~~ (5단계에서 candidate 제거) | 실제 2025 원본 | **candidate 제외** |
| utils/gradcam.py, guided_backprop.py, guided_gradcam.py (최종) | ❌ | ✅ | ✅(report판) | `restored-from-report/webapp/utils/*.py` | 문서 원문 복원 | 공개 가능 |
| utils/roi.py | ❌ | ✅ | ✅ | `restored-from-report/webapp/utils/roi.py` | 문서 원문 복원 (1단계 정정) | 공개 가능 |
| model/LSG_model.h5 | ✅(원본 폴더에만) | 경로만 언급 | △ 초기/4-class 계열로 추정 | ~~`original/source-snapshot/model/LSG_model.h5`~~ (5단계에서 candidate 제거) | 실제 2025 원본 | **candidate 제외**(provenance 불확실 + 최종 코드 경로 불일치) |
| model/ckpt_best.h5 | ❌ | 경로만 언급 | - | 없음 | 공개 제외(파일 없음) | 해당 없음 |
| model/model(11.11)/4class model.h5, 4class mata model.h5, 8class mata model.json, 4class model_meta.json | ❌ | 경로만 언급 | - | 없음 | 공개 제외(파일 없음) | 해당 없음 |
| static/logo.png | ✅(원본 폴더에만) | - | - | ~~`original/source-snapshot/static/logo.png`~~ (5단계에서 candidate 제거) | 실제 2025 원본 | **candidate 제외**(runtime-reconstruction에도 애초에 미포함) |
| README.md (초기 저장소 README) | ✅(원본 폴더에만) | - | ❌ (EfficientNetB3·8-class 설명이 실제 최종 코드와 불일치) | ~~`original/source-snapshot/README.md`~~ (5단계에서 candidate 제거) | 실제 2025 원본 | **candidate 제외**(내용 신뢰성 낮음 + source-snapshot 전체 제거에 따름) |
| 학습 파이프라인(최종, DenseNet121/ResNet50/VGG16) | ❌ | ✅ | ✅ | `restored-from-report/training/report_training_pipeline.py` | 문서 원문 복원 | 공개 가능 |
| Jupyter Notebook 7개 (커스텀 CNN) | ✅ | - | ❌ 중간 실험 단계 | `original/notebooks/` | 실제 2025 원본 | 공개 가능 |
| HTML evolution 텍스트 4종 | ✅ | - | ❌ 중간 UI 단계 | `original/html-evolution/` | 실제 2025 원본 | 공개 가능 |
| grad cam 기존 코드.txt | ✅(원본 폴더에만 존재, 이번 단계 미복사) | - | ❌ | 미복사 | 실제 2025 원본(작업본 없음) | 미정 — 지시 목록에 없어 2단계 복사 대상에서 제외, 3단계에서 재검토 |
| 시스템 구성도.drawio | ✅ | - | ❌ 커스텀 CNN 기준(구설계) | `original/diagrams/시스템 구성도.drawio` | 실제 2025 원본 | 공개 가능(단 "최종 아키텍처"로 오인되지 않도록 캡션 필요) |
| 시스템흐름도.drawio.pdf | ✅ | - | ❌ 동일 사유 | `original/diagrams/시스템흐름도.drawio.pdf` | 실제 2025 원본 | 공개 가능 |
| app_broken.py | ❌ | ✅(손상 상태 그대로) | ❌ 실행 불가 | `restored-from-report/reference-only/app_broken.py` | 문서 원문 복원 + 참고용 | 공개 가능(참고자료로 명시) |
| 최종보고서 원본(.hwpx, 31MB) | ✅ | - | ✅ Source of Truth | 미복사(원본 폴더에만 존재) | 공개 보류 | PII·이미지 186장 미검수 |
| 회의록/개인매뉴얼/논문조사/시연영상 | ✅ | - | - | 미복사 | 공개 보류 | PII/용량/미검수 |
| Dataset (AI Hub·안심존) | ❌(원본 폴더에도 없음) | 경로만 언급 | - | 없음 | 공개 제외 | 재배포 불가 추정 |

## 요약 (2단계 기준, 정정됨)
- `[실제 2025 원본]`로 새 작업폴더에 복사된 파일: **24개** (source-snapshot 11 + notebooks 7 + html-evolution 4 + diagrams 2)
- `[문서 원문 복원]`(canonical, `restored-from-report/`)로 새로 생성된 파일: **9개**
- `[신규 재구성]`: docs 6 + evidence 2 = **8개**
- `[신규 재구현]`: **0개**
- 합계: 24 + 9 + 8 = **41개** (2단계 종료 시점 전체 파일 수와 일치)

## Runtime Copy (3단계 신규 — `runtime-reconstruction/`)

| 파일 | canonical evidence 위치 | runtime layout copy 위치 | SHA256 동일 여부 |
|---|---|---|---|
| app.py | `restored-from-report/webapp/app.py` | `runtime-reconstruction/app.py` | ✅ identical |
| templates/index.html | `restored-from-report/webapp/templates/index.html` | `runtime-reconstruction/templates/index.html` | ✅ identical |
| utils/preprocess.py | `restored-from-report/webapp/utils/preprocess.py` | `runtime-reconstruction/utils/preprocess.py` | ✅ identical |
| utils/gradcam.py | `restored-from-report/webapp/utils/gradcam.py` | `runtime-reconstruction/utils/gradcam.py` | ✅ identical |
| utils/guided_backprop.py | `restored-from-report/webapp/utils/guided_backprop.py` | `runtime-reconstruction/utils/guided_backprop.py` | ✅ identical |
| utils/guided_gradcam.py | `restored-from-report/webapp/utils/guided_gradcam.py` | `runtime-reconstruction/utils/guided_gradcam.py` | ✅ identical |
| utils/roi.py | `restored-from-report/webapp/utils/roi.py` | `runtime-reconstruction/utils/roi.py` | ✅ identical |
| utils/__init__.py | (canonical 없음 — 원문에 없음) | `runtime-reconstruction/utils/__init__.py` | 해당 없음, `[신규 재구성]`, 빈 파일 |
| model/README.md | (canonical 없음) | `runtime-reconstruction/model/README.md` | 해당 없음, `[신규 재구성]` |
| requirements/*.txt | (canonical 없음) | `runtime-reconstruction/requirements/` | 해당 없음, `[신규 재구성]` |

**3단계 누적 요약**: `[실제 2025 원본]` 24 + `[문서 원문 복원, canonical]` 9 + `[문서 원문 복원, runtime copy]` 7(중복 카운트 별도 표시) + `[신규 재구성]` 8(docs/evidence) + 5(runtime의 __init__.py, model/README.md, webapp.txt, training.txt — 4개 파일) + `[신규 재구현]` 0.

## 5단계 최종 (Public candidate 기준, source-snapshot 제거 후)

- `[실제 2025 원본]`(candidate 유지): notebooks 7 + html-evolution 4 + diagrams 2 = **13개** (source-snapshot 11개는 candidate에서 제거, 원본 폴더에만 존재)
- `[문서 원문 복원]` canonical: **9개**
- `[문서 원문 복원, runtime copy]`: **7개**(중복 표시)
- `[신규 재구성]`: docs 13(4단계 4개 포함, 5단계 publication-scope.md 포함) + evidence 4 + runtime의 신규 4개(`__init__.py`, `model/README.md`, `requirements/*.txt` 2개) + `README.md` + `.gitignore` = **23개**
- `[신규 재구현]`: **0개**
- **최종 candidate 파일 총계(실측): 51개** — 4단계 종료 59개 − source-snapshot 11개(제거) + 5단계 신규 3개(`README.md`, `.gitignore`, `docs/publication-scope.md`) = 51개. (`[문서 원문 복원, runtime copy]` 7개는 canonical 9개와 내용이 겹치는 별도 배치본이라 총계에는 포함되지만 "원본 코드 벌크"로 중복 카운트하지 않음)
