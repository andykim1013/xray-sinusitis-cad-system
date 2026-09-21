# Provenance (출처 분류 체계)

이 저장소의 모든 파일은 아래 7개 범주 중 하나로 분류된다. 분류가 불확실한 항목은 추측으로 상위 범주에 넣지 않고 `[공개 보류]`로 유지한다.

## ✅ 해결됨(5단계): `debug_ocr_input.png`는 Public candidate에서 제거되었음

이 파일은 원본 `Sinusitis-UI-HTML--main` 저장소 루트에 실제로 포함되어 있던 자산이라 2단계에서 "source snapshot 내부 앱 asset"으로 판단해 함께 복사했으나, 육안 확인 결과 **실제 두개골/부비동 X-ray 영상**이며 이미지 중앙에 `"KYUH to DeepNatur..."` 형태의 병원측 워터마크가 찍혀 있음을 확인했다(KYUH = 건양대학교병원으로 추정). **5단계에서 `original/source-snapshot/` 전체를 Public candidate 작업 사본에서 제거하면서 이 파일도 함께 제거되었다.** 원본 폴더(`C:\...\3학년 2학기 설계\모델 코드자료\...`)에는 그대로 보존되어 있으며, 그쪽에도 여전히 절대 GitHub에 올리지 않는다.

## 분류 정의

| 범주 | 정의 |
|---|---|
| `[실제 2025 원본]` | 2025년 프로젝트 진행 당시 실제 파일로 남아 있던 자료 (실행 여부와 무관, 파일 그 자체가 실물로 존재) |
| `[문서 원문 복원]` | 최종보고서(`1조_최종보고서 .hwpx`)에 실제 선택 가능한 코드 텍스트가 존재하며, 그것을 의미 변경 없이 그대로 파일로 옮긴 것 |
| `[신규 재구성]` | README, 폴더 구조, provenance 문서 등 2026년 GitHub 정리를 위해 새로 만든 것 (코드 본문이 아님) |
| `[신규 재구현]` | 원본 코드가 없어 문서/화면/설계 근거만으로 새로 작성해야 하는 기능. **이번 2단계에서는 0개.** |
| `[참고용 / 실행대상 아님]` | `app_broken.py` 등 손상되었거나 이전 실험 단계의 코드. 원문 그대로 보존하되 실행 대상 아님 |
| `[공개 보류]` | 소유권·PII·기밀 확인이 끝나지 않은 자료 |
| `[공개 제외]` | Dataset, PII, 캐시 등 공개 저장소에 포함하지 않을 자료 |

## 컴포넌트별 provenance 표

| 컴포넌트 | 경로 | 분류 | 비고 |
|---|---|---|---|
| Flask 앱 (초기/구버전) | `original/source-snapshot/app.py` | `[실제 2025 원본]` | 4클래스, `LSG_model.h5` 로딩. 최종 버전보다 이전 단계 |
| Flask 앱 (최종본) | `restored-from-report/webapp/app.py` | `[문서 원문 복원]` | 최종보고서 부록#6 "- app.py 코드" 섹션에서 그대로 옮김. 8/4클래스 동시 지원, `/medical`, `/patient`, `/api/chat` 포함 |
| index.html (초기/구버전) | `original/source-snapshot/templates/index.html` | `[실제 2025 원본]` | 단순 업로드 폼, 의료진/환자 모드 없음 |
| index.html (최종본) | `restored-from-report/webapp/templates/index.html` | `[문서 원문 복원]` | 부록#6 "외부 UI 코드(index.HTML)" 섹션 전문. 의료진/환자 모드, 3-tab 진단 UI 포함 |
| preprocess.py (초기) | `original/source-snapshot/utils/preprocess.py` | `[실제 2025 원본]` | OCR(pytesseract) 기반 좌우 반전 보정 포함, 더 복잡한 버전 |
| preprocess.py (최종) | `restored-from-report/webapp/utils/preprocess.py` | `[문서 원문 복원]` | 부록#6. OCR 로직 없이 단순 그레이스케일 변환만 수행 — **actual보다 더 단순화됨**(§ Actual vs Report diff 참고) |
| gradcam.py (초기) | `original/source-snapshot/utils/gradcam.py` | `[실제 2025 원본]` | |
| gradcam.py (최종) | `restored-from-report/webapp/utils/gradcam.py` | `[문서 원문 복원]` | 입력 구조 처리(`model.input`)가 개선된 버전 |
| guided_backprop.py (초기) | `original/source-snapshot/utils/guided_backprop.py` | `[실제 2025 원본]` | |
| guided_backprop.py (최종) | `restored-from-report/webapp/utils/guided_backprop.py` | `[문서 원문 복원]` | `keras.backend` 대신 `tensorflow.keras.activations` 사용, None-gradient 방어 로직 추가 |
| guided_gradcam.py (초기) | `original/source-snapshot/utils/guided_gradcam.py` | `[실제 2025 원본]` | |
| guided_gradcam.py (최종) | `restored-from-report/webapp/utils/guided_gradcam.py` | `[문서 원문 복원]` | 초기본과 매우 유사(가장 변화 적음) |
| **utils/roi.py** | `restored-from-report/webapp/utils/roi.py` | `[문서 원문 복원]` | ⚠️ **1단계 분석 정정 사항** — 1단계에서는 "함수명만 확인, 본문 코드 완전 소실"로 판단했으나, 재추출(XML 엔티티 디코딩 보정) 결과 보고서 부록#6에 "- roi.py 코드"라는 명시적 제목과 함께 `_clamp`, `zscore_normalize_roi`, `calculate_roi_statistics`, `generate_gradcam_heatmap`, `get_sinus_boxes`, `_score_to_color`, `summarize_side_scores`, `draw_boxes_on_image` 전체 함수 본문이 selectable text로 존재함을 확인. 실물 소스 파일로는 어디에도 남아있지 않으므로 `original/`에는 없고, `[신규 재구현]`이 아니라 `[문서 원문 복원]`으로 분류함 |
| 학습 파이프라인(최종) | `restored-from-report/training/report_training_pipeline.py` | `[문서 원문 복원]` | 부록#6 "부비동 딥러닝 코드(안심존)" 섹션. DenseNet121/ResNet50/VGG16 비교, Focal Loss, AugMix, ROI Crop. **파일명은 보고서에 명시되어 있지 않아 2026년 정리 과정에서 `report_training_pipeline.py`로 새로 부여함(코드 본문은 100% 원문)** |
| app_broken.py | `restored-from-report/reference-only/app_broken.py` | `[문서 원문 복원]` + `[참고용 / 실행대상 아님]` | 보고서 원문 자체가 문단 순서가 깨진 상태(정적 문법 검사 결과 77행에서 SyntaxError). 원문 그대로 보존, 절대 수정하지 않음 |
| Jupyter Notebook 7개 | `original/notebooks/` | `[실제 2025 원본]` | 커스텀 CNN 기반 6/8클래스 실험. 최종 채택 아키텍처(DenseNet121)와 다름 — **중간 실험 단계**로 분류 |
| HTML evolution 텍스트 4종 | `original/html-evolution/` | `[실제 2025 원본]` | UI 발전 중간 단계. 최종 UI 아님 |
| `시스템 구성도.drawio`, `시스템흐름도.drawio.pdf` | `original/diagrams/` | `[실제 2025 원본]` | 커스텀 CNN 기준 다이어그램. **최종 DenseNet121 아키텍처와 불일치** — 이전 설계 단계 산출물로 추정(추론, 문서에 명시된 사실 아님) |
| `Sinusitis-UI-HTML--main` 저장소 스냅샷 전체 | `original/source-snapshot/` | `[실제 2025 원본]` + `[공개 보류]` | 아래 "Source Snapshot 소유권 상태" 참고 |
| `debug_ocr_input.png` | `original/source-snapshot/debug_ocr_input.png` | `[실제 2025 원본]` + `[공개 보류]` | **실제 의료 X-ray 영상 + 병원 워터마크("KYUH to DeepNatur...") 확인됨. 위 긴급 확인 항목 참고. 사람 확인 전 공개 금지** |
| `model/LSG_model.h5` | `original/source-snapshot/model/LSG_model.h5` | `[실제 2025 원본]` | **주의**: 이 파일을 "최종 DenseNet121 8-class weight"라고 표현하지 말 것. 1단계 분석상 초기/4-class 계열 weight로 추정되며, 정확한 아키텍처·클래스 수는 파일 자체에서 미검증(가중치 로드/추론을 이번 단계에서 실행하지 않았기 때문) |
| 최종 8/4클래스 학습 weight (`ckpt_best.h5`, `4class model.h5` 등) | (없음) | `[공개 제외]`(재현 불가) | 실물 파일 자체가 원본 폴더에 없음. 재학습으로 "복원"하는 것도 금지(안심존 데이터 자체가 없어 동일 가중치 재현 불가) |
| Dataset (AI Hub / 안심존) | (없음) | `[공개 제외]` | 병원 폐쇄망 자산. 재배포 가능 여부 문서에 명시되지 않음 |
| 최종보고서 원본(`.hwpx`), 회의록, 개인 매뉴얼, 논문조사, 시연영상 | (복사하지 않음) | `[공개 보류]` | PII·용량·이미지 186장 미검수 문제로 이번 단계에서 작업폴더에 복사하지 않음. READ-ONLY 소스로만 사용 |

## `runtime-reconstruction/` (3단계 생성, 4단계에서 실제 import/route 실행으로 검증됨)

> **4단계 갱신**: `runtime-reconstruction/`의 7개 report-restored 파일은 격리 venv에서 `import app` 및 `test_client()` 기반 8개 라우트 테스트를 실제로 통과했다(Flask/UI 수준). AI 추론·Grad-CAM은 최종 weight가 없어 검증하지 못했다. 상세: `docs/runtime-verification.md`. 이 과정에서 소스 파일은 1바이트도 수정하지 않았다(SHA256 재검증 완료).

| 컴포넌트 | 경로 | 분류 | 비고 |
|---|---|---|---|
| app.py (runtime copy) | `runtime-reconstruction/app.py` | 내용=`[문서 원문 복원]`(canonical과 SHA256 동일), 배치 구조=`[신규 재구성]` | `restored-from-report/webapp/app.py`의 byte-identical 복제본 |
| templates/index.html (runtime copy) | `runtime-reconstruction/templates/index.html` | 내용=`[문서 원문 복원]`, 배치=`[신규 재구성]` | 동일, SHA256 identical 확인 |
| utils/preprocess.py, gradcam.py, guided_backprop.py, guided_gradcam.py, roi.py (runtime copy) | `runtime-reconstruction/utils/*.py` | 내용=`[문서 원문 복원]`, 배치=`[신규 재구성]` | 5개 전부 SHA256 identical 확인 |
| `utils/__init__.py` | `runtime-reconstruction/utils/__init__.py` | `[신규 재구성]` | 빈 파일(0 bytes). 최종보고서에 `__init__.py` 코드 원문이 없어 새로 생성. 기능 코드 없음 |
| `model/README.md` | `runtime-reconstruction/model/README.md` | `[신규 재구성]` | weight 없음을 설명하는 contract 문서, weight 자체는 미생성 |
| `requirements/webapp.txt`, `requirements/training.txt` | `runtime-reconstruction/requirements/` | `[신규 재구성]` | import 정적 추출 기반, 버전 미고정 |

`app_broken.py`와 `report_training_pipeline.py`는 `runtime-reconstruction/`으로 복사하지 않았다(지시사항 §29, §30) — canonical 위치(`restored-from-report/reference-only/`, `restored-from-report/training/`)만 유지.

## 공개 Candidate 분류 (5단계 최종 확정)

> **5단계 갱신**: `original/source-snapshot/`(Hold 대상 전체)은 Public candidate(`xray-sinusitis-cad-system/` 작업 사본)에서 **물리적으로 제거**했다. 원본 학기설계 프로젝트 폴더(`.../3학년 2학기 설계/모델 코드자료/Sinusitis-UI-HTML--main/`, 이 Public candidate 바깥의 로컬 원본 경로)에는 그대로 보존되어 있으며, 이 문서의 아래 내용(SHA256, 소유권 미확정 근거 등)은 **역사적 기록으로 삭제하지 않고 유지**한다. 상세 근거: `docs/publication-scope.md`.

| 분류 | 대상 | 근거 |
|---|---|---|
| **Safe candidate (Public 포함)** | `restored-from-report/`, `runtime-reconstruction/`, `docs/`, `evidence/`, `original/notebooks/`, `original/html-evolution/`, `original/diagrams/`, `README.md`, `.gitignore` | Secret/PII 스캔 통과(0건), 소유권 이슈 없음 |
| **제거됨(5단계)** | `original/source-snapshot/`(전체, `debug_ocr_input.png` 포함) | 원 GitHub 저장소 owner/URL 미확인 + 의료영상 포함 + LSG_model.h5 provenance 불확실. **candidate에서만 제거, 원본 폴더는 보존** |
| **Exclude(애초에 없음)** | 누락된 model weight/meta, dataset, `__pycache__`/`*.pyc` | 실물이 존재하지 않아 생성하지 않음(재현 불가) |

## Source Snapshot 소유권 상태 (역사적 기록 — 매우 중요, Public candidate에서는 제거됨)

`original/source-snapshot/`(원래 폴더명 `Sinusitis-UI-HTML--main`, **5단계에서 Public candidate 작업 사본으로부터 제거되었으며 원본 폴더에는 계속 보존됨**)은 GitHub의 "Code → Download ZIP" 형태로 보이는 중첩 폴더 구조를 가지고 있으나:

- `.git` 메타데이터가 존재하지 않음
- 원 저장소 URL, owner 계정을 확인할 수 있는 근거가 원본 폴더 어디에도 없음
- 팀원 중 한 명이 최종보고서 작품후기에서 "변경된 사항은 깃허브와 단체 채팅방에 공유했다"고 서술한 바 있어, 팀 자체 GitHub 저장소의 특정 시점 스냅샷일 가능성이 있음

**따라서 이 자료는 외부 repository라고 단정하지도, 팀 자체 repository라고 단정하지도 않는다.** 로컬 작업폴더(`original/source-snapshot/`)로 복사하여 보존하는 것은 허용되나, 소유권이 확인되기 전까지는 `[실제 2025 원본]` + `[공개 보류]`로 동시에 표시하며, 이 상태로는 공개(GitHub public repo) 대상으로 확정하지 않는다.

## 이번 2단계/3단계 누적 `[신규 재구현]` 파일: **0개**

지시받은 대로 `utils/roi.py`, Gemini 실제 연동, 판독소견 저장 backend, 최종 weight 재생성/재학습, dummy model 생성, PDF 기능, 로그인 기능 중 어느 것도 이번 3단계까지 작성하지 않았다. `utils/roi.py`는 정정 사항에 따라 `[문서 원문 복원]`으로 이미 존재하므로 재구현 대상에서 제외되었다.
