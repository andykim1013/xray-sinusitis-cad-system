# Runtime Verification Report (4단계)

## 목적
1~3단계에서 확정한 정적 분석 결과("모델 없이도 Flask 서버가 뜰 것이다" 등)가 **실제 실행에서도 맞는지** 검증한다. 기능을 고치거나 새로 만드는 단계가 아니며, `restored-from-report/`·`runtime-reconstruction/`의 소스코드는 **단 한 글자도 수정하지 않았다.**

## 검증 날짜 및 환경
2026-09-21, **2026년 아카이브 검증 환경**(2025년 원본 개발 환경이 아님). 상세: `evidence/runtime-environment.txt`
- Python 3.12.3 (miniconda3 base), 격리 venv를 `%TEMP%\xray-sinusitis-runtime-verify`에 생성(Repository 후보 밖)
- Flask 3.1.3, Pillow 12.3.0, numpy 2.5.3, tensorflow 2.21.0, opencv-python 5.0.0.93, matplotlib 3.11.2 — 1차 시도로 전체 설치 성공, 버전 전환/재시도 없었음

## Model/Data 상태 (변경 없음)
`original/source-snapshot/model/LSG_model.h5`, `debug_ocr_input.png`는 이번 검증에서 **전혀 사용/복사하지 않음**. `runtime-reconstruction/model/`은 여전히 비어있음(README.md만 존재). 최종 weight 5개 경로는 여전히 "존재하지 않음" 상태 그대로.

## Import 결과
```
$ cd runtime-reconstruction
$ python -c "import app; print('APP_IMPORT_OK')"

❌ 8클래스 모델 로딩 실패: ... model/ckpt_best.h5 ... No such file or directory
❌ 4class model.h5 로딩 실패: ... model/model(11.11)/4class model.h5 ... No such file or directory
❌ 4클래스 모델 로딩 완전 실패 - 호환성 문제: ... 4class mata model.h5 ... No such file or directory
⚠️ 8클래스 모델만 사용하여 계속 진행합니다.
⚠️ 메타데이터 로딩 실패, 기본값 사용: ... 8class mata model.json
APP_IMPORT_OK
```
**Exit code: 0.** 정적 분석에서 예측한 대로 모델 로딩 실패가 앱 임포트를 막지 않음을 실증 확인.

## Flask App Object / URL Map
`app.app`은 `flask.app.Flask` 인스턴스로 확인됨.

실제 등록된 URL map (9개 — 정적 분석의 8개 + Flask 기본 `/static/<path:filename>` 라우트):
```
GET  /
POST /api/chat
POST /api/switch-mode
GET  /logout
GET  /medical
POST /predict
GET  /patient
GET  /test
GET  /static/<path:filename>
```

## Route Test Matrix (Flask `test_client()`, 실제 HTTP 서버 미기동)

| Test | Expected | Actual | Status | Notes |
|---|---|---|---|---|
| `import app` | 성공 | `APP_IMPORT_OK`, exit 0 | **PASS** | 모델 로딩 실패는 캐치됨 |
| Flask app object | Flask 인스턴스 | 확인됨 | **PASS** | |
| URL map | 8개 라우트 | 9개(Flask 기본 static 라우트 포함) | **PASS** | |
| `GET /` | 200 | 200, `<title>부비동염 AI 진단 시스템 — 통합 진료 플랫폼</title>`, 19,507 bytes | **PASS** | |
| `GET /medical` | 200 | 200, **19,507 bytes(= `/`와 byte 길이 동일)** | **PASS / EXPECTED-LIMITATION** | `mode` context 변수가 index.html 어디에도 `{% if mode %}` 형태로 쓰이지 않음(정적 재검사로 확인) — 의료진/환자 전환은 100% 클라이언트 JS(`switchMode()`)로만 동작, 서버는 mode에 따라 다른 HTML을 만들지 않음 |
| `GET /patient` | 200 | 200, 19,507 bytes(동일) | **PASS / EXPECTED-LIMITATION** | 위와 동일한 사유 |
| `POST /api/switch-mode` | 200 JSON | 200, `{mode, status}` | **PASS** | |
| `POST /api/chat` (질문: "안녕하세요") | 200 JSON, 외부 API 없음 | 200, `{response}`(41자), **외부 네트워크 호출 코드 자체가 없음(정적 확인)** | **PASS** | 규칙기반 확정 |
| `GET /logout` | 200 "로그아웃 완료" | 정확히 일치 | **PASS** | `login.html` 도달 불가 분기, 영향 없음 재확인 |
| `GET /test` | 500 예상 | **500 Internal Server Error** | **EXPECTED-LIMITATION** | `test_basic.html` 없음, 정적 예측과 정확히 일치 |
| `POST /predict` (파일 없음) | 200 graceful | 200, 19,630 bytes | **PASS / EXPECTED-LIMITATION(신규 발견)** | 코드상 `error_msg` context 변수가 설정되지만, **index.html에 `error_msg`를 참조하는 부분이 전혀 없어(0건) 화면에 안내문구가 실제로 나타나지 않음** — 정적분석으로는 발견 못하고 실제 실행/응답 본문 검사로만 발견된 report 원문 자체의 app.py↔index.html contract gap |
| `POST /predict` (합성 체크보드 이미지, 96×96, 순수 기술 테스트용) | 200 graceful, 모델 없어 예측 미수행 | 200, 20,364 bytes, 예측 결과 카드(`{% if prediction %}` 블록) 렌더 안 됨 | **PASS / EXPECTED-LIMITATION** | 전처리(PIL/numpy)까지는 정상 통과, `selected_model is None` 분기로 조기 반환 — ROI/GradCAM 코드는 호출조차 되지 않음(**NOT TESTABLE**) |
| localhost 실서버 기동 | 선택사항 | **미수행(생략)** | N/A | `test_client()` 검증으로 충분하다고 판단, 별도 포트/브라우저 불필요 |

## 합성 테스트 이미지에 대한 설명
`/predict` 업로드 테스트에 사용한 이미지는 **8×8 흑백 체크보드 패턴을 96×96으로 리사이즈**한 순수 기술 검증용 PNG로, 메모리(`io.BytesIO`)에서만 생성했다. 의료 영상도 아니고, X-ray처럼 보이도록 만들지도 않았으며, Repository에 저장하지 않았다.

## Verdict 분리 (매우 중요)

| 영역 | 판정 |
|---|---|
| Flask core runtime | **PASS** |
| Main UI (`/`) | **PASS** |
| Medical mode 화면 | **PASS**(렌더 성공) / **EXPECTED-LIMITATION**(서버 사이드로는 mode별 차이 없음) |
| Patient mode 화면 | 동일 |
| Mode switching 로직 | **EXPECTED-LIMITATION** — 클라이언트 JS 로직(`switchMode`)은 `test_client()`로 검증 불가(브라우저 JS 미실행), 서버 사이드 분기는 사실상 없음이 확인됨 |
| Rule-based 챗봇 | **PASS** |
| `/predict` 오류 처리(크래시 없음) | **PASS** |
| `/predict` 사용자 안내 문구 표시 | **EXPECTED-LIMITATION**(표시 안 됨, report 원문 자체의 gap) |
| **AI 실제 추론(inference)** | **NOT TESTABLE** — 최종 weight 없음 |
| **Grad-CAM / Guided Grad-CAM / ROI 진단 근거** | **NOT TESTABLE** — 모델 없어 코드 경로 자체가 실행되지 않음 |
| Training pipeline | **미실행**(지시에 따라 의도적으로 실행하지 않음) |
| 의료 성능(정확도 등) | **미재현**(`report-stated, not independently reproduced` 유지) |

## 금지 표현 재확인
아래처럼 표현하지 않았음: "전체 시스템 검증 완료", "AI 진단 기능 검증 완료", "최종 모델 검증 완료", "의료 성능 검증 완료", "end-to-end 검증 완료". 사용한 표현은 정확히 **"Flask/UI runtime verified"** 수준으로 한정한다.

## Source 수정 여부
**0건.** Runtime 중 발견된 모든 사항(`/test` 500, `error_msg` 미표시, mode 서버사이드 무영향)은 기록만 하고 고치지 않았다.

## 신규 기능 구현 여부
**0건.**

## 발견된 Runtime 문제 — 향후 수정 후보 (이번 단계에서는 작성하지 않음)

| 문제 | 파일 | 증상 | 원인(추정) | 수정 후보 provenance |
|---|---|---|---|---|
| `/test` 500 | `app.py` `test_basic()`, `test_basic.html` | FileNotFoundError | 템플릿 파일 자체가 원본 어디에도 없음 | 새 템플릿 작성 시 `[신규 재구현]`(원 기능을 모르므로), 또는 라우트를 비활성화하는 정도라면 `[신규 재구성]` |
| `error_msg` 미표시 | `templates/index.html` | 안내 문구가 화면에 안 나타남 | index.html에 해당 Jinja 블록이 애초에 없음(report 원문 자체의 gap) | index.html에 `{% if error_msg %}` 블록 추가는 **기능을 새로 만드는 것이 아니라 이미 있는 backend 값을 노출하는 정도**이므로 판단이 애매 — 사용자 결정 필요, 기본은 원문 그대로 보존 |
| medical/patient 모드가 서버 사이드로 구분되지 않음 | `app.py` `medical_dashboard()`/`patient_view()`, `templates/index.html` | 두 라우트가 동일 HTML 반환 | 애초에 클라이언트 JS로만 설계됨(의도된 설계일 가능성 높음) | 문제라기보다 설계 특성 — 수정 불필요로 판단 |

이 표는 **기록용이며, 이번 단계에서 어떤 항목도 실제로 수정하지 않았다.**
