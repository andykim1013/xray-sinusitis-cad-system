# Report Code Sections — 정적 분석 결과

실행하지 않고 정적으로만 분석한 결과. 코드 원문은 수정하지 않았다.

## Python 구문(ast.parse) 검사 결과

| 파일 | 결과 |
|---|---|
| `restored-from-report/training/report_training_pipeline.py` | syntax valid |
| `restored-from-report/webapp/app.py` | syntax valid |
| `restored-from-report/webapp/utils/preprocess.py` | syntax valid |
| `restored-from-report/webapp/utils/gradcam.py` | syntax valid |
| `restored-from-report/webapp/utils/guided_backprop.py` | syntax valid |
| `restored-from-report/webapp/utils/guided_gradcam.py` | syntax valid |
| `restored-from-report/webapp/utils/roi.py` | syntax valid |
| `restored-from-report/reference-only/app_broken.py` | **syntax invalid due to source text — line 77: unmatched ')'** (원문 자체의 손상, 수정하지 않음) |

## 복원한 최종 `app.py` — Route 목록

| Route | Method | Function | Template | 비고 |
|---|---|---|---|---|
| `/` | GET | `index` | `index.html` | |
| `/test` | GET | `test_basic` | `test_basic.html`(파일 없음) | 실행 시 FileNotFoundError 예상(정적 판단) |
| `/predict` | POST | `predict` | `index.html` | 8/4클래스 선택, ROI 재분류, GradCAM 히트맵 생성 로직 포함 |
| `/medical` | GET | `medical_dashboard` | `index.html`(mode='medical') | |
| `/patient` | GET | `patient_view` | `index.html`(mode='patient') | |
| `/api/switch-mode` | POST | `switch_mode` | (JSON) | |
| `/api/chat` | POST | `ai_chat` | (JSON) | **규칙기반**(키워드 매칭). `generate_diagnosis_explanation`, `generate_general_response` 호출. Gemini/HTTP 외부 호출 없음(정적 검사로 확인) |
| `/logout` | GET | `logout` | 죽은 분기(`if False`) | `login.html` 참조하지만 도달 불가능 |

## Import 목록 (복원한 app.py)
```
from __future__ import annotations
import json
import io
import base64
from typing import Dict, Optional, Any, TYPE_CHECKING
from flask import Flask, render_template, request, jsonify
```
(TensorFlow/Keras는 `_load_models_and_classes()` 함수 내부에서 지연 임포트)

## Model/Weight Path Inventory (app.py 정적 추출)
- `model/ckpt_best.h5` — 실제 파일 없음
- `model/model(11.11)/4class model.h5` — 실제 파일 없음
- `model/model(11.11)/4class mata model.h5`(원문 그대로, "meta"의 오탈자로 추정) — 실제 파일 없음
- `model/model(11.11)/8class mata model.json` — 실제 파일 없음
- `model/model(11.11)/4class model_meta.json` — 실제 파일 없음
- (참고: `original/source-snapshot/model/LSG_model.h5`는 실물로 존재하나 이 파일은 report 최종 app.py에서 참조하는 경로와 다름 — report 최종 app.py는 `model/ckpt_best.h5`를 8클래스로, `model/model(11.11)/4class model.h5`를 4클래스로 기대함. 반면 `app_broken.py`는 `model/LSG_model.h5`를 4클래스로 참조 — 즉 **app_broken.py가 실물로 남은 LSG_model.h5와 경로가 일치하는 유일한 버전**)

## Dataset Path Inventory
- `/tf/KYUH_data/64/` — `report_training_pipeline.py`의 `BASE_IMG_DIR`
- `./data`, 환경변수 `SINUS_XRAY_ROOT` — `original/notebooks/` 7개 공통

## 외부 CDN (복원한 index.html)
```
https://cdn.jsdelivr.net/npm/chart.js
https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js
https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js
```
html2canvas/jsPDF는 `<script>` 태그로만 로드되고, 실제 PDF 생성 호출 코드는 index.html/app.py 어디에도 없음(정적 검사로 확인) — 회의록 8차 "PDF 다운로드 기능은 PPT부분에서 일단 제외" 결정과 일치.

## 의료진 판독소견 UI vs Backend
- index.html에 버튼 3개 확인: `임시 저장`, `판독 완료`, `환자에게 전달`
- app.py에는 이 버튼에 대응하는 라우트/저장 로직이 **없음**(정적 검사로 확인, `reading`/`note`/`save` 키워드 매칭 결과 0건)
- → UI만 존재, backend 미구현으로 확정

## Actual(source-snapshot) vs Report(restored) 유사도 (difflib SequenceMatcher, line 단위)

| 파일 | actual 줄수 | report 줄수 | 유사도 | 판정 |
|---|---|---|---|---|
| app.py | 62 | 653 | 0.050 | major difference(구조 완전히 다름 — 라우트 8개 vs 1개) |
| index.html | 149 | 668 | 0.022 | major difference(단순 폼 vs 의료진/환자 모드 전체 UI) |
| preprocess.py | 85 | 43 | 0.094 | major difference — **actual이 오히려 더 복잡함**(OCR 좌우반전 보정 포함), report 최종본은 이 로직이 빠진 단순화 버전 |
| gradcam.py | 58 | 52 | 0.400 | minor~major 중간 — 입력 처리(`model.input`) 및 다중 출력 방어 로직 추가 |
| guided_backprop.py | 43 | 44 | 0.276 | major difference — `keras.backend` → `tensorflow.keras.activations` 전환, None-gradient 방어 추가 |
| guided_gradcam.py | 61 | 54 | 0.835 | **거의 동일**(minor difference) — 변수명 일부 정리 수준 |

## 이번 정적 분석에서 다루지 않은 것 (의도적으로 실행하지 않음)
- `pip install`, `python app.py`, `flask run`, TensorFlow `load_model`, 브라우저 실행 — 전부 미실행
- 정확도/혼동행렬/ROC 재현 — 미실행(원본 로그·weight·dataset 부재로 애초에 불가능)
