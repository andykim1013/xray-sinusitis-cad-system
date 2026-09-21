# Reconstruction Plan

> **3단계 갱신**: Phase B의 project structure/requirements 작성이 `runtime-reconstruction/`으로 완료되었다(단, README.md/.gitignore/git 작업은 여전히 보류). 아래 체크박스를 실제 상태에 맞게 갱신했다.

## Phase A — 문서 원문 복원 검증
- [ ] 사람이 최종보고서 부록#6 원문과 `restored-from-report/` 각 파일을 페이지 단위로 재대조 (미완료 — 여전히 사람 확인 필요)
- [ ] `evidence/report-code-manifest.md`의 line range가 실제 보고서 페이지와 맞는지 확인(현재는 "extraction 상 라인 번호"만 신뢰 가능, 보고서 페이지 번호 매핑은 미검증)
- [x] `app_broken.py`의 손상 구간이 실제로 원문 자체의 손상인지 확인 — **3단계에서 `ast.parse`로 재확인, line 77 SyntaxError는 원문 손상으로 판단**(extraction 아티팩트 아님, `runtime-reconstruction`에는 포함하지 않음)

## Phase B — 실행 가능한 project structure 재구성 (`[신규 재구성]`)
- [x] `runtime-reconstruction/requirements/webapp.txt`, `training.txt` 작성 완료(버전 미고정, 3단계)
- [x] `restored-from-report/`를 실행 기준(canonical)으로 결정, `original/source-snapshot/`은 소유권 미확정으로 runtime source에서 제외(3단계)
- [ ] README.md 작성(provenance 배지 포함) — 여전히 보류(4단계 이후)
- [ ] `.gitignore` 작성 — 여전히 보류

## Phase C — `utils/roi.py` 근거 기반 신규 재구현
**정정**: `utils/roi.py`는 문서 원문으로 이미 복원되었으므로 이 Phase는 **불필요해짐**. 대신 아래로 대체:
- [ ] 복원된 `restored-from-report/webapp/utils/roi.py`가 `app.py`가 기대하는 함수 시그니처와 정확히 일치하는지 정적 대조(실행 없이)

## Phase D — 누락 model 없이 가능한 demo/runtime 전략 검토
- [ ] 8/4클래스 weight가 없는 상태에서 UI만 시연 가능한 "mock 모드" 필요 여부 논의(모델 로딩 실패 시 이미 코드상 graceful fallback이 있음 — §app.py `error_msg` 분기)
- [ ] 공개 가능한 대체 X-ray 이미지(라이선스 확인된 공개 데이터셋)로 UI 데모를 만들지 여부는 사용자 결정 필요
- [ ] 재학습을 한다면 "재현(reproduction)"이지 "복원(restoration)"이 아님을 문서에 명시

## Phase E — build/run 검증
- [ ] `pip install` 및 `flask run` 은 사용자가 별도 세션에서 명시적으로 요청할 때만 수행 — **3단계에서도 미실행**
- [ ] TensorFlow model load, 브라우저 실행 등은 이번 provenance 확정 단계에는 포함하지 않음

## Phase F — Runtime Test Gate (3단계 정적 판정 → 4단계 실제 실행 검증 완료)
- [x] app.py의 top-level import가 `flask`뿐임을 `ast` 기반으로 확인 → 정적 잠정 결론(3단계)
- [x] **4단계에서 격리 venv로 실제 검증 완료** — `python -c "import app"` exit 0, Flask app 객체 생성 확인, `test_client()`로 8개 라우트 전수 테스트. 정적 예측이 대부분 실증되었고, `error_msg` 미표시·mode 서버사이드 무영향이라는 **실행해봐야 알 수 있던 사실**도 추가로 발견됨. 상세: `docs/runtime-verification.md`
- [x] 원문 source는 4단계에서도 **전혀 수정하지 않음**(SHA256 재검증으로 확인)

## Phase G — 다음 단계 Gate 판정 (4단계 결과)
Flask/UI core는 원문 무수정 상태로 실제 동작이 확인되었고, 남은 제한(`/test` 500, `error_msg` 미표시, 모델 부재로 인한 AI 추론 불가)은 전부 "원문 자체의 특성" 또는 "실물 asset 부재"로 설명되며 **source 자체의 구조적 결함이 아니다.** 따라서:
- [x] **Gate A 선택**: Runtime source 수정 없이 핵심 UI/Flask 동작 확인됨 → 다음은 Public candidate 정리(README/.gitignore) 단계로 이동 가능
- [ ] Gate B(compatibility patch), Gate C(corrected runtime copy), Gate D(환경 재선정) — **해당 없음**(불필요로 판정)

## Phase H — Public Candidate 최종 정리 (5단계, 완료)
- [x] `original/source-snapshot/`(Hold 대상)을 Public candidate 작업 사본에서 제거(원본 폴더는 보존) — `debug_ocr_input.png`, `LSG_model.h5`도 함께 제거됨
- [x] `original/notebooks/`, `html-evolution/`, `diagrams/` 공개 안전성 재검사 완료(secret/PII 0건, 노트북 이미지 출력 3건은 전부 순수 matplotlib 막대그래프로 육안 확인)
- [x] `README.md`, `.gitignore` 작성 완료
- [x] `docs/publication-scope.md` 신규 작성
- [x] `docs/provenance.md`, `docs/source-inventory.md`를 source-snapshot 제거 사실에 맞게 갱신(역사적 기록은 삭제하지 않음)
- [x] Public candidate 전체 대상 secret/PII/의료자산/weight/dataset/cache/대용량파일/markdown링크/notebook JSON/syntax 최종 감사 완료(0건)
- [ ] `git init` 이하 Git 작업 — **여전히 미착수**(다음 단계에서 사용자 승인 후)

## Optional Enhancement (원래 완성되어 있었다고 표현 금지)
아래는 "선택적 향후 개선"이며, 2025년 원본 프로젝트가 이미 완성한 기능이 아니다:
- Gemini API 실제 연동 (현재는 규칙기반 응답만 존재)
- 의료진 판독소견 저장 backend(DB 또는 파일 영속화)
- PDF 내보내기 기능 활성화(현재 CDN 참조만 존재, 실제 호출 코드 없음)

## 재구현 Gate (다음 단계 착수 전 최종 점검표)

| Component | Evidence | Missing source | Can reconstruct? | Confidence | Should reconstruct next? |
|---|---|---|---|---|---|
| `utils/roi.py` | 부록#6 원문 8개 함수 전체 | 없음(복원 완료) | 이미 완료 | High | 아니오 — 이미 완료 |
| `requirements.txt` | import 정적 추출 목록 | 정확한 버전 정보 | 가능(버전은 추정 표시 필요) | Medium | 예(Phase B) |
| project structure(실행 가능 형태) | 복원된 app.py/index.html/utils | 누락 weight, dataset | 부분 가능(모델 없이 UI까지는) | Medium | 예(Phase B/D) |
| 누락 model 전략 | 없음(재현 불가 확정) | 8/4class weight, dataset | 재학습만 가능(원 가중치 재현 불가) | Low(원본 재현 기준) | 사용자 결정 필요 |
| Gemini 실연동 | 화면 설명 1건, 코드 근거 0건, 팀원 회고로 미완료 확인 | 전체 | 신규 작성만 가능(재구현 아닌 신규 기능) | Low(원본성 기준) | 사용자 결정 필요, 기본은 보류 |
| 판독소견 저장 backend | UI(textarea+버튼)만 존재 | 전체 backend | 신규 작성만 가능 | Low(원본성 기준) | 사용자 결정 필요, 기본은 보류 |
