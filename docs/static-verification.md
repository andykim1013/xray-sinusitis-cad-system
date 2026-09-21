# Static Verification Report

> **4단계 갱신**: 이 문서 작성 시점 이후 실제 runtime verification이 수행되었다. 결과는 `docs/runtime-verification.md` 참고. 아래 내용은 "실행 없이 정적으로만 판단한 시점"의 기록으로 원문 그대로 보존한다.

**runtime executed = NO(이 문서 작성 시점 기준).** 아래는 모두 `ast.parse`, 정규식 기반 텍스트 분석, 파일 존재 여부 비교만으로 수행한 정적 검사 결과다. `pip install`, `flask run`, `python app.py`, TensorFlow `load_model`, notebook 실행, 브라우저 실행은 전혀 수행하지 않았다.

## 1. Syntax Parse (`ast.parse`)

| 파일 | 결과 |
|---|---|
| `runtime-reconstruction/app.py` | syntax valid |
| `runtime-reconstruction/utils/preprocess.py` | syntax valid |
| `runtime-reconstruction/utils/gradcam.py` | syntax valid |
| `runtime-reconstruction/utils/guided_backprop.py` | syntax valid |
| `runtime-reconstruction/utils/guided_gradcam.py` | syntax valid |
| `runtime-reconstruction/utils/roi.py` | syntax valid |
| (참고) `restored-from-report/reference-only/app_broken.py` | syntax invalid — line 77 unmatched ')' (원문 손상, runtime-reconstruction에 포함하지 않음) |

## 2. Local Import Resolution
`utils.preprocess`, `utils.roi`(5개 함수 전부), `utils.gradcam`/`utils.guided_backprop`(상대 import) 전부 실제 파일로 해결됨. **local module 누락 0건.**

## 3. Route Analysis
8개 라우트 전부 확인(`/`, `/test`, `/predict`, `/medical`, `/patient`, `/api/switch-mode`, `/api/chat`, `/logout`). 상세: `docs/runtime-contract.md`

## 4. Template Presence

| Template | 존재 여부 | 참조 라우트 |
|---|---|---|
| `index.html` | ✅ `runtime-reconstruction/templates/index.html` | `/`, `/predict`, `/medical`, `/patient` |
| `test_basic.html` | ❌ 없음 | `/test` (500 에러 예상, 서버 전체엔 영향 없음) |
| `login.html` | ❌ 없음 | `/logout` (도달 불가능한 죽은 분기, 실질 영향 없음) |

## 5. Model Path Presence
`docs/model-assets.md` 참고 — 5개 경로 전부 실제 파일 없음. 새로 생성하지 않음.

## 6. Secret 검사 (app.py + index.html 재검사)
`gemini`, `genai`, `api_key`, `apikey`, `requests.get/post`, `openai`, `GOOGLE_API_KEY`, `AIza` — **전부 미발견(False).**

## 7. PII 검사
`runtime-reconstruction/` 전체 파일에 전화번호/이메일/학번 패턴 없음(신규 생성 파일이므로 원본 문서 텍스트를 옮기지 않은 코드 파일만 존재하여 PII 유입 경로 자체가 없음).

## 8. External API 의존성
`/api/chat` 정적 분석 결과 규칙기반(`generate_diagnosis_explanation`, `generate_general_response`)만 존재, 외부 HTTP 호출·API 키 요구 **없음**.

## 9. Frontend CDN
Chart.js(사용됨), html2canvas 1.4.1(미사용), jsPDF 2.5.1(미사용). 상세: `docs/dependency-map.md`

## 10. 의료/임상 표현 스캔 (index.html)
`진단`(30회), `AI 진단`(8회), `의료진`(18회), `환자`(5회), `판독`(6회), `치료`(6회) 등 확인. **이번 단계에서는 수정하지 않았으며**, 향후 README/Disclaimer 작성 시 다음을 명시할 필요가 있음을 기록:
> 본 프로젝트는 교육/학기설계용 진단 보조 프로토타입이며, 의료기기가 아니고 실제 의료 판단 용도로 사용될 수 없다.

## 11. 하드코딩된 성능 수치
`app.py`, `index.html`에 `97.84%`, `90~93%` 등 하드코딩된 수치 **없음(0건)**. 이 수치들은 보고서 텍스트/이미지에만 존재하며, `[report-stated value, not independently reproduced]`로 분류됨. 삭제·수정하지 않음(애초에 코드에 없었음).

## 12. 정적 결론
- Python 구문: 6/6 valid (app_broken.py 제외)
- Local import: 0건 누락
- 외부 필수 의존성: `flask` (모듈 최상단), 나머지는 함수 내부 지연 import
- **결론: `flask` 패키지만 설치되면 `app.py` import 및 Flask 앱 객체 생성 자체는 정적 구조상 가능해 보인다.** (§Runtime Test Gate, 다음 문서 참고)
