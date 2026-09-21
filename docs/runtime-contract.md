# Runtime Contract (정적 분석 기준, 실행하지 않음)

## Entrypoint
`runtime-reconstruction/app.py` — `if __name__ == '__main__': app.run(debug=True, host='0.0.0.0', port=5002)`

## Import 구조상 중요한 사실
`app.py`의 **모듈 최상단(top-level) import는 `flask`뿐**이다(`json`, `io`, `base64`, `typing`, `__future__`는 표준 라이브러리). `PIL`, `numpy`, `tensorflow`, `cv2`는 전부 함수 내부(`_load_models_and_classes()`, `predict()`)에서 **지연 import**되며, 특히 `_load_models_and_classes()`는 전체가 `try/except Exception`으로 감싸여 있어 TensorFlow가 설치되어 있지 않거나 모델 파일이 없어도 **예외가 앱 밖으로 전파되지 않고 `None`을 반환**한다.

## Flask Routes

| Route | Method | Function | Template | Context 변수 | model 필요 여부 | missing asset 영향 |
|---|---|---|---|---|---|---|
| `/` | GET | `index` | `index.html` | 없음 | 불필요 | 없음 |
| `/test` | GET | `test_basic` | `test_basic.html`(파일 직접 read, render_template 아님) | 없음 | 불필요 | **`test_basic.html` 없음 → 호출 시 FileNotFoundError(500), 서버 시작에는 영향 없음** |
| `/predict` | POST | `predict` | `index.html` | `prediction, class_names_8, class_names_4, probs, image_data, boxed_image_data, left_score, right_score, model_type, (error_msg)` | **필요**(없으면 `error_msg` 분기로 안내 문구 반환, 500 아님) | 모델 없으면 예측 불가하지만 200 응답은 가능(graceful) |
| `/medical` | GET | `medical_dashboard` | `index.html`(mode='medical') | `mode` | 불필요 | 없음 |
| `/patient` | GET | `patient_view` | `index.html`(mode='patient') | `mode` | 불필요 | 없음 |
| `/api/switch-mode` | POST | `switch_mode` | (JSON) | - | 불필요 | 없음 |
| `/api/chat` | POST | `ai_chat` | (JSON) | - | **불필요**(규칙기반, 외부 API 없음) | 없음 |
| `/logout` | GET | `logout` | `login.html` 참조하지만 `if False`로 **never evaluated** | - | 불필요 | **없음(도달 불가능한 죽은 분기라 login.html 부재는 실질적 영향 0)** |

## Local Module Resolution (정적 검사)
- `from utils.preprocess import preprocess_and_correct` → `runtime-reconstruction/utils/preprocess.py`에 정의됨 ✅
- `from utils.roi import summarize_side_scores, draw_boxes_on_image, calculate_roi_statistics, get_sinus_boxes, generate_gradcam_heatmap` → `utils/roi.py`에 **5개 함수 모두 정의됨, 미해결 이름 0개** ✅
- `utils/guided_gradcam.py`의 상대 import(`from .guided_backprop import ...`, `from .gradcam import ...`) → 두 파일 모두 `utils/` 내 존재 ✅
- **local module 결핍 없음.** 결핍은 오직 model weight/meta 파일(§docs/model-assets.md)과 `test_basic.html`뿐.

## Static Asset Contract
- `templates/index.html`에서 `<img id="hospitalLogo" src="logo.png" ...>` — **주의**: `/static/logo.png`나 `url_for('static', ...)`이 아닌 **bare relative path**로 참조되어 있어, Flask 기본 정적 파일 서빙 규칙과 맞지 않는다(설령 `static/logo.png`가 존재해도 이 경로로는 정상 로드되지 않을 가능성이 높음 — 이는 report 원문 자체의 특성이며 수정하지 않았다). 다행히 `onerror="this.style.display='none'; ...textcontent 'KY' 표시"` fallback이 있어 로고 로딩 실패가 페이지 렌더링을 막지는 않는다.
- `logo.png` 실물 자산은 `runtime-reconstruction/`에 **의도적으로 복사하지 않음**(source-snapshot ownership 미확정, §docs/provenance.md).

## Expected Input / Output (`/predict`)
- Input: `multipart/form-data`, 필드 `image`(파일), `model_type`(`'8class'` 또는 `'4class'`, 기본값 `'8class'`)
- Output: `index.html` 재렌더링 — 예측 클래스명, 신뢰도(%), 클래스별 확률 배열, base64 인코딩된 원본/ROI 오버레이 이미지, 좌/우 스코어

## Missing Blockers 요약
| Blocker | 서버 시작(startup) 차단? | 특정 라우트만 차단? |
|---|---|---|
| 8/4클래스 weight 파일 없음 | ❌ 아니오 | ✅ `/predict`만(graceful degrade) |
| `utils/roi.py` | 해당 없음(이미 복원 완료) | - |
| `test_basic.html` 없음 | ❌ 아니오 | ✅ `/test`만(500 에러) |
| `login.html` 없음 | ❌ 아니오 | ❌ 어떤 라우트도 영향 없음(죽은 분기) |
| `logo.png` 없음 | ❌ 아니오 | 없음(이미지만 안 보임, onerror fallback 존재) |
| Flask 패키지 자체 미설치 | ✅ **예**(module import 자체가 실패) | - |

**이번 단계에서는 어떤 blocker도 해소하기 위한 코드 수정을 하지 않았다.** 표는 순수 정적 판단 결과다.
