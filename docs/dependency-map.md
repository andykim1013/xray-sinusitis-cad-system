# Dependency Map

`runtime-reconstruction/`의 실제 import 문만을 근거로 작성. 실행/설치는 하지 않았으며, 버전은 추측하지 않았다.

## Python — webapp (app.py + utils/*)

| Import | pip package | 사용 파일 | runtime/training | version evidence | exact version known? |
|---|---|---|---|---|---|
| `flask` | `Flask` | app.py | runtime | 없음 | ❌ 알 수 없음 |
| `PIL` | `Pillow` | app.py, utils/preprocess.py | runtime | 없음 | ❌ |
| `numpy` | `numpy` | app.py, utils/preprocess.py, gradcam.py, guided_backprop.py, guided_gradcam.py, roi.py | runtime | 없음 | ❌ |
| `tensorflow` | `tensorflow` | app.py(지연 import), utils/gradcam.py, guided_backprop.py | runtime | 없음 | ❌ |
| `cv2` | `opencv-python` | app.py(지연 import, try/except 내부), utils/roi.py | runtime | 없음 | ❌ |
| `matplotlib` | `matplotlib` | utils/guided_gradcam.py | runtime | 없음 | ❌ |
| `json`, `io`, `base64`, `typing`, `traceback`, `__future__` | (표준 라이브러리) | app.py 등 | runtime | Python 표준 | 해당 없음 |

**참고**: `pytesseract`는 runtime(report-restored) `preprocess.py`에는 **없음** — `original/source-snapshot/utils/preprocess.py`(초기 버전)에만 존재하는 legacy dependency. `webapp.txt`에 포함하지 않았다.

## Python — training (report_training_pipeline.py, canonical 위치만 참고, requirements는 별도 파일)

| Import | pip package | version evidence | exact version known? |
|---|---|---|---|
| `tensorflow` | `tensorflow` | 없음 | ❌ |
| `numpy` | `numpy` | 없음 | ❌ |
| `pandas` | `pandas` | 없음 | ❌ |
| `matplotlib` | `matplotlib` | 없음 | ❌ |
| `sklearn` | `scikit-learn` | 없음 | ❌ |
| `os`, `re`, `sys`, `json`, `random`, `traceback`, `time` | (표준 라이브러리) | - | 해당 없음 |

## Frontend CDN (index.html)

| Library | CDN URL | 명시된 version | import and used? |
|---|---|---|---|
| Chart.js | `https://cdn.jsdelivr.net/npm/chart.js` | (버전 미명시, latest 태그) | ✅ 사용됨(`new Chart(...)`, 클래스별 확률 막대그래프) |
| html2canvas | `https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js` | 1.4.1 | ❌ **import되었으나 미사용**(스크립트 태그만 존재, 호출 코드 없음) |
| jsPDF | `https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js` | 2.5.1 | ❌ **import되었으나 미사용** |

html2canvas/jsPDF는 회의록 8차 "PDF 다운로드 기능은 일단 제외" 결정의 잔여물로 판단됨(§ evidence/report-code-sections.md).

## Python 원본 버전 관련 흔적
- 원본 폴더의 `__pycache__/*.pyc`가 `cpython-39` 태그를 가짐 → **최소 한 개발 환경에서 Python 3.9가 사용된 흔적**으로만 기록. 이것이 report-restored 최종 코드가 실제로 실행된 버전이라고 확정하지 않음.
- 2단계에서 확인한 노트북 metadata: `language_info.version: "3.8.10"`(모델 코드자료 소속 4개) / 버전 정보 없음(반출해야할코드 소속 3개) — 노트북 간에도 버전 정보가 일치하지 않음.
- **결론**: 정확한 Python 원본 버전을 확정할 수 없음. "3.9"로 단정하지 않는다.

## 현재 PC(2026 archival reconstruction environment) — 참고용, 원본 아님
```
python --version → Python 3.12.3 (miniconda3)
```
이는 **이번 정리 작업을 수행 중인 2026년 환경**이며 2025년 원본 개발 환경이 아니다. 설치/변경 없이 조회만 했다.
