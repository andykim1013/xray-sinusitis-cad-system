# X-ray 이미지 기반 부비동염 진단 보조 시스템

**X-ray Image-Based Computer-Aided Diagnosis System for Sinusitis**

> ⚠️ **Disclaimer**
> 본 프로젝트는 2025학년도 대학 학기설계 과정에서 제작된 교육·연구 목적의 진단 보조 prototype입니다.
> 의료기기가 아니며 임상적으로 검증된 진단 시스템이 아닙니다.
> 실제 환자의 진단·치료·복약 등 의료적 의사결정에 사용해서는 안 됩니다.

---

## 프로젝트 개요

- 2025학년도 2학기, 의료IT공학 관련 대학 팀 설계 프로젝트(교과목: 설계 및 프로젝트 심화Ⅱ)
- 4인 팀 프로젝트
- X-ray 영상을 이용해 부비동염 분류를 보조하고, Grad-CAM 계열 시각화를 통해 모델 판단 근거를 보여주는 **Flask 기반 진단 보조 UI prototype**

이 저장소는 원본 프로젝트 폴더에 실제로 남아있던 자료와, 최종보고서에 원문 텍스트로 남아있던 최종 코드를 근거 기반으로 구분·복원하여 정리한 **아카이브**입니다. 자세한 배경은 [docs/version-history.md](docs/version-history.md), 분류 기준은 [docs/provenance.md](docs/provenance.md)를 참고하세요.

## 구현된 기능 (코드 근거 있음)

아래는 최종보고서 부록에 실제 코드 텍스트로 남아있던 것을 그대로 복원한 것입니다(`restored-from-report/`, `runtime-reconstruction/`).

- 4-class / 8-class 부비동염 분류 모델 **학습 코드**(DenseNet121 최종 채택, ResNet50/VGG16 비교 코드 포함)
- Flask 기반 웹 UI(`app.py`, `templates/index.html`) — 업로드, 모델 선택, 결과 표시
- 의료진 모드 / 환자 모드 UI 전환(클라이언트 사이드)
- X-ray 업로드 및 전처리(`utils/preprocess.py`)
- Grad-CAM(`utils/gradcam.py`), Guided Backprop(`utils/guided_backprop.py`), Guided Grad-CAM(`utils/guided_gradcam.py`)
- ROI 기반 병변 위치 시각화·통계 코드(`utils/roi.py`)
- 규칙 기반(rule-based) 챗봇(`/api/chat`)
- 모드 전환 API(`/api/switch-mode`)

> **중요**: 위 코드는 전부 실제로 존재하지만, **최종 학습 weight 파일이 아카이브에 없어 실제 AI 추론(inference)은 현재 검증하지 못했습니다.** "코드가 있다"와 "AI가 실제로 작동함을 확인했다"는 다른 이야기입니다. 아래 [Runtime 검증 결과](#2026-공개-아카이브-runtime-검증-결과) 섹션에서 정확히 구분합니다.

## 부분 구현 / 미구현 기능

| 기능 | 상태 |
|---|---|
| Gemini 챗봇 실연동 | **미구현** — UI/화면 설명에는 언급되나, 실제 `/api/chat` 코드는 외부 API 호출이 없는 규칙 기반 응답만 존재 |
| 의료진 판독소견 저장 | **UI만 존재** — 저장 버튼은 있으나 backend route/영속화 로직 없음 |
| PDF 다운로드 | **기획 후 최종 범위에서 제외** — 회의록에 명시적 제외 결정 기록, CDN 스크립트 참조만 잔존(미사용) |
| 로그인/인증 | **실질 미구현** — `/logout`은 항상 도달하지 않는 죽은 분기로 연결됨 |
| `/test` 라우트 | **동작 안 함** — 참조하는 `test_basic.html`이 아카이브에 없어 500 응답 |

## Architecture

```
[Browser / index.html]
         │  (업로드, 모드 선택은 클라이언트 JS가 주도)
         ▼
[Flask app.py]
   ├─ GET  /                index.html 렌더
   ├─ GET  /medical         index.html 렌더 (mode='medical', 서버 응답은 / 와 동일 HTML)
   ├─ GET  /patient         index.html 렌더 (mode='patient', 서버 응답은 / 와 동일 HTML)
   ├─ POST /predict         업로드 이미지 처리 → 모델 추론 → 결과 렌더
   ├─ POST /api/switch-mode 모드 전환 응답(JSON)
   ├─ POST /api/chat        규칙 기반 응답(JSON, 외부 API 없음)
   ├─ GET  /test            test_basic.html 없음 → 500
   └─ GET  /logout          죽은 분기, 항상 "로그아웃 완료"만 반환
         │
         ├─ utils/preprocess.py   (그레이스케일·리사이즈·정규화)
         ├─ utils/roi.py          (ROI 통계/박스, GradCAM 히트맵 합성)
         ├─ utils/gradcam.py
         ├─ utils/guided_backprop.py
         └─ utils/guided_gradcam.py
         │
         ▼
[8/4-class model weight]
  └─ 현재 이 저장소에는 없음 (아래 "Model Weight" 섹션 참고)
```

## Model Architecture

최종보고서에 복원된 최종 학습 코드는 **DenseNet121**을 백본으로 하며, ResNet50/VGG16과의 비교 실험 코드도 함께 포함되어 있습니다(`restored-from-report/training/report_training_pipeline.py`).

`original/notebooks/`에 남아있는 7개 Jupyter Notebook은 Conv2D 블록을 직접 쌓은 **커스텀 CNN 기반 중간 실험**이며, 최종 채택 아키텍처가 아닙니다. `original/diagrams/`의 다이어그램 역시 이 커스텀 CNN 설계 단계의 자료로, 최종 아키텍처를 나타내지 않습니다.

## 성능 수치

최종보고서에는 4-class 약 90~93%, 8-class 97.84%라는 검증 정확도가 기재되어 있습니다. **이 수치는 최종보고서에 기재된 값(report-stated)이며, 원시 학습 로그·weight·dataset이 아카이브에 없어 이번 정리 과정에서 독립적으로 재현·검증하지 못했습니다.**

## 2026 공개 아카이브 Runtime 검증 결과

2026년, 격리된 Python 가상환경에서 `restored-from-report/`를 한 글자도 수정하지 않은 상태로 실제 실행하여 검증했습니다(상세: [docs/runtime-verification.md](docs/runtime-verification.md)).

| 항목 | 결과 |
|---|---|
| Python environment | 3.12.3 (2026 검증 환경, 2025 원본 환경 아님) |
| Dependencies install (Flask/Pillow/numpy/tensorflow/opencv-python/matplotlib) | PASS |
| TensorFlow 2.21.0 설치 | PASS |
| `import app` | PASS (exit code 0) |
| Flask app 객체 생성 | PASS |
| `GET /` | 200 |
| `GET /medical` | 200 |
| `GET /patient` | 200 |
| `POST /api/switch-mode` | 200 |
| `POST /api/chat` | 200 |
| `GET /logout` | 200 |
| `GET /test` | 500 (예상된 제한 — `test_basic.html` 없음) |
| `POST /predict` 오류 처리 | PASS (크래시 없이 200, graceful degrade) |
| **실제 AI 추론(inference)** | **NOT TESTABLE** (최종 weight 없음) |
| **Grad-CAM / Guided Grad-CAM 실행** | **NOT TESTABLE** (모델 없어 코드 경로 자체가 실행되지 않음) |
| Training pipeline 실행 | 미실행(의도적으로 실행하지 않음) |
| 성능 재현 | 미실행 |

위 dependency 버전(Flask 3.1.3, Pillow 12.3.0, numpy 2.5.3, tensorflow 2.21.0, opencv-python 5.0.0.93, matplotlib 3.11.2)은 **2026년 검증 환경에서 실제로 설치된 버전**이며, 2025년 원본 개발 당시 버전이 아닙니다(원본 버전 정보는 남아있지 않음).

**Flask/UI 레이어가 실제로 동작하는 것을 확인한 것과, AI 모델이 검증된 것은 다릅니다. 이 저장소는 전자만 확인되었습니다.**

## Known Limitations (원문 코드 자체의 특성, 수정하지 않음)

- `error_msg`(모델 없음 안내 메시지)가 `app.py`에서 설정되지만, `index.html`에 이를 표시하는 부분이 없어 화면에 나타나지 않습니다.
- `index.html`이 로고 이미지를 `<img src="logo.png">`처럼 상대경로로 참조하는데, Flask의 정적 파일 서빙 규칙과 맞지 않아 실제로는 로고가 표시되지 않을 수 있습니다(`onerror` fallback으로 페이지 자체는 정상 렌더링됨).
- `/medical`, `/patient` 라우트는 서버가 반환하는 HTML이 `/`와 완전히 동일합니다. 의료진/환자 모드 구분은 주로 클라이언트 JavaScript(`switchMode()`)가 담당하는 것으로 보입니다.
- `/test`는 참조 파일이 없어 500을 반환합니다.

## Model Weight

최종 8-class/4-class 학습 weight(`ckpt_best.h5`, `4class model.h5` 등)와 클래스명 메타 JSON은 이 아카이브 어디에도 없습니다. 원본 프로젝트 폴더에는 `LSG_model.h5`라는 weight가 하나 남아있었지만, 최종 코드가 기대하는 파일명/경로와 일치하지 않고 출처(소유권)도 확정할 수 없어 이 저장소에는 포함하지 않았습니다. 상세: [docs/model-assets.md](docs/model-assets.md)

## Dataset

학습에 사용된 Dataset(AI Hub 제공, 병원 "안심존" 경유)은 이 저장소에 포함되어 있지 않습니다. 재배포 가능 여부가 원본 문서 어디에도 명시되어 있지 않으며, 원본 자체가 병원 폐쇄망 자산이기 때문입니다.

## 챗봇(`/api/chat`)

현재 코드는 **키워드 매칭 기반 규칙 응답**만 수행하며, 외부 API 호출(Gemini 등)이 없습니다. 화면 설명 문구에는 "제미나이(Gemini) API 연결"이라는 언급이 있으나, 실제 최종 코드에서는 확인되지 않았고 팀 내부 기록(작품 후기)에도 "챗봇과 진단 결과를 완전히 연동하지 못했다"는 내용이 있어, 초기 기획 또는 시도 단계에 머문 것으로 판단됩니다.

## 실행 방법

```bash
cd runtime-reconstruction
python -m venv .venv
```

Windows(PowerShell)에서 가상환경 활성화 후 의존성 설치:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements/webapp.txt
python app.py
```

> 최종 model weight가 없으므로 **UI/Flask 동작 확인은 가능하지만, 실제 X-ray 추론(inference)은 수행할 수 없습니다.** 업로드 테스트가 필요하다면 실제 환자 영상이 아닌 **비의료 synthetic 이미지**(예: 단색/체커보드 PNG)로 기술적 업로드 동작만 확인하시길 권장합니다.

## Provenance (출처)

| 영역 | 상태 |
|---|---|
| `restored-from-report/` | `[문서 원문 복원]` — 최종보고서 부록에 실제 텍스트로 존재하던 코드, 의미 변경 없이 그대로 복원 |
| `runtime-reconstruction/`의 7개 source | 문서 원문 복원 코드의 **byte-identical 실행 배치본**(SHA256 동일) |
| `runtime-reconstruction/`의 구조·설정(`utils/__init__.py`, `model/README.md`, `requirements/*.txt`) | `[신규 재구성]` |
| `original/notebooks/` | `[실제 2025 원본]` / 중간 실험 코드 |
| `original/html-evolution/` | `[실제 2025 원본]` / UI 발전 과정 |
| `original/diagrams/` | `[실제 2025 원본]` / 이전(커스텀 CNN) 설계 |
| `[신규 재구현]`(원본 근거 없이 새로 작성한 기능) | **0개** — 누락된 기능을 임의로 새로 구현해서 원본인 것처럼 제시하지 않았습니다 |

제외된 자료(원 GitHub 소유권 미확정 source-snapshot, 의료영상, 최종보고서 원본, 회의록, 시연영상, Dataset, 최종 weight)와 그 이유는 [docs/publication-scope.md](docs/publication-scope.md)에 상세히 기록되어 있습니다.

## 문서

- [docs/provenance.md](docs/provenance.md) — 출처 분류 체계 및 컴포넌트별 판정
- [docs/publication-scope.md](docs/publication-scope.md) — 공개/제외 범위와 사유
- [docs/source-inventory.md](docs/source-inventory.md) — 파일별 실제/문서 소스 존재 여부
- [docs/version-history.md](docs/version-history.md) — 코드 진화 과정(근거 기반)
- [docs/evidence-matrix.md](docs/evidence-matrix.md) — 기능별 증거 매트릭스
- [docs/dependency-map.md](docs/dependency-map.md) — import 기반 의존성 목록
- [docs/runtime-contract.md](docs/runtime-contract.md) — 라우트/템플릿/모델 정적 계약
- [docs/model-assets.md](docs/model-assets.md) — 누락 model weight/meta 목록
- [docs/static-verification.md](docs/static-verification.md) — 정적 검증 결과
- [docs/runtime-verification.md](docs/runtime-verification.md) — 실제 실행 검증 결과
- [docs/missing-components.md](docs/missing-components.md) — 누락 컴포넌트와 처리 방침
- [docs/reconstruction-plan.md](docs/reconstruction-plan.md) — 단계별 작업 계획과 진행상황
- [evidence/report-code-manifest.md](evidence/report-code-manifest.md) — 복원 코드의 보고서 원문 근거
- [evidence/report-code-sections.md](evidence/report-code-sections.md) — 복원 코드 정적 분석 결과
- [evidence/runtime-environment.txt](evidence/runtime-environment.txt) — Runtime 검증 환경 기록

## Repository 구조

```
xray-sinusitis-cad-system/
├── README.md
├── .gitignore
├── restored-from-report/     ([문서 원문 복원] canonical)
│   ├── webapp/                app.py, templates/index.html, utils/*.py
│   ├── training/               report_training_pipeline.py
│   └── reference-only/         app_broken.py (손상된 원문, 실행대상 아님)
├── runtime-reconstruction/    (실행 가능한 배치 구조)
│   ├── app.py / templates/ / utils/
│   ├── model/README.md         (weight 없음 — contract 문서)
│   └── requirements/           webapp.txt, training.txt
├── original/                  ([실제 2025 원본], 중간 산출물)
│   ├── notebooks/
│   ├── html-evolution/
│   └── diagrams/
├── docs/
└── evidence/
```
