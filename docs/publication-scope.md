# Publication Scope (5단계 확정, 6단계 사용자 승인 반영)

이 문서는 "무엇을 GitHub에 올리고, 무엇을 올리지 않는지"를 확정한다. `[신규 재구성]`.

## 🏥 의료데이터 공개 금지 원칙 (6단계, 사용자 명시적 요구 — 최우선 원칙)

**건양대학병원 의료데이터는 외부 공유가 불가능하므로, 이 Public Repository 안에는 의료 데이터 이미지가 단 한 장도 포함되어서는 안 된다.** 이는 법적 판단이 아니라 **사용자가 직접 결정한 공개 범위 원칙**이다. 다음은 형태를 불문하고 전부 절대 공개 금지 자료로 취급한다:

- 실제 환자 X-ray, 실제 병원 X-ray, DICOM 이미지
- CT/MRI/X-ray 원본 또는 캡처, 병원 워터마크가 있는 영상, 환자 ID가 포함된 영상
- 의료영상 screenshot/thumbnail/base64, Notebook output에 embedded된 실제 X-ray
- drawio/PDF 등에 embedded된 실제 의료영상

**공개 여부가 애매하면 공개 제외를 우선한다.**

### 6단계 전수 감사 결과 (파일 형태를 불문하고 확인)

| 검사 대상 | 방법 | 결과 |
|---|---|---|
| 일반 이미지 파일(`*.png/*.jpg/*.dcm` 등) | 확장자 전수 검색 | **0건** |
| DICOM 시그니처 | 파일 헤더 바이트(`DICM`) + 파일명 검사 | **0건** |
| `original/notebooks/*.ipynb` (7개) embedded image | JSON 파싱 후 output의 `image/*` MIME 전수 추출·디코딩·육안 확인 | 3건 발견 — **전부 동일한 matplotlib 클래스분포 막대그래프**(37,230 bytes), 실제 X-ray 아님 |
| Notebook 내 환자식별정보 | 정규식 스캔(patient_id/accession/study_uid 등) | **0건**(데이터 경로 문자열 `/tf/KYUH_data/`만 존재, 실제 파일명 목록 없음) |
| `original/diagrams/시스템 구성도.drawio` embedded image | XML 내 `image=data:image/...` 패턴 추출·디코딩·육안 확인 | 8건 발견 — **전부 범용 스톡 아이콘**(X-ray 아이콘, AI 아이콘, 눈/스캔 아이콘, 데이터베이스 아이콘, 브라우저 아이콘, 리포트 아이콘, 의료진단 아이콘, 배경 도형 1개) — 사실적 사진/실제 의료영상 아님, flat-design 일러스트 확인 |
| `original/diagrams/시스템흐름도.drawio.pdf` | `pypdf`로 페이지·이미지 객체 정식 파싱(정규식 추정이 아닌 라이브러리 파싱) | 1페이지, **embedded image 0건**(순수 벡터 도형+텍스트) |
| `original/html-evolution/*.txt` (4개) `data:image`/`base64,` 패턴 | 정확한 위치 문맥 확인 | 전부 `data:image/png;base64,{{ image_data }}` 형태의 **Jinja2 템플릿 플레이스홀더**(런타임에 사용자가 업로드해야 채워짐) — 실제 이미지 바이트 없음 |
| `restored-from-report/`, `runtime-reconstruction/` 소스 코드 | 300자 이상 연속 base64-like 문자열 탐색 | **0건**(업로드된 이미지를 처리하는 코드만 존재, 번들된 데이터 없음) |

**추가 정리 (2026-12-16):** 노트북 4개의 실행 출력에서 병원 영상 파일명 5개와 영상 수·클래스별 개수를 삭제했다. 코드 셀은 바꾸지 않았다. 따라서 이 노트북 4개는 `evidence/baseline-step3-sha256.txt`의 해시와 일치하지 않는다.

**결론: 실제 환자 X-ray, 병원 X-ray, DICOM, 워터마크 영상, embedded 의료영상, raw dataset, 환자식별정보 — 전부 0건.**

| 대상 | 포함/제외 | 이유 | provenance |
|---|---|---|---|
| `restored-from-report/` (canonical, 9개 파일) | **포함** | 최종보고서 부록#6 원문 코드, secret/PII 0건 확인 | `[문서 원문 복원]` |
| `runtime-reconstruction/` (7개 report-restored + 4개 신규) | **포함** | 실제 import/route 실행으로 검증됨(4단계), secret/PII 0건 | 내용=`[문서 원문 복원]`, 구조=`[신규 재구성]` |
| `original/notebooks/` (7개) | **포함** | 중간 실험 코드, secret/PII 0건, 이미지 출력 3건은 전부 순수 matplotlib 막대그래프(클래스 분포 통계)로 육안 확인, 의료영상 아님 | `[실제 2025 원본]` |
| `original/html-evolution/` (4개) | **포함** | UI 발전 과정 텍스트, secret/PII 0건 | `[실제 2025 원본]` |
| `original/diagrams/` (2개) | **포함** | 기술 다이어그램(커스텀 CNN 기준, 이전 설계), secret/PII 0건 | `[실제 2025 원본]` |
| `docs/`, `evidence/` | **포함** | 신규 작성 provenance/검증 문서, secret/PII 0건 | `[신규 재구성]` |
| `README.md`, `.gitignore` | **포함** | 5단계 신규 작성 | `[신규 재구성]` |
| `original/source-snapshot/`(app.py, index.html, utils/*, README.md 등 초기 소스) | **제외** | 원 GitHub 저장소 owner/URL 미확정, README 내용이 실제 코드와 불일치. **원본(`C:\...\3학년 2학기 설계\모델 코드자료\...`)에는 그대로 보존됨** | `[실제 2025 원본]` + `[공개 보류]` → Public candidate에서는 제외 |
| `original/source-snapshot/debug_ocr_input.png` | **제외** | 실제 의료 X-ray + 병원 워터마크("KYUH to DeepNatur...") | `[공개 제외]` |
| `original/source-snapshot/model/LSG_model.h5` | **제외** | source-snapshot 소유권 미확정 + report 최종 runtime이 기대하는 파일명/경로와 불일치, 최종 weight와 동일하다고 확인 불가 | `[공개 제외]` |
| 최종보고서 원본(`.hwpx`) | **미포함(애초에 복사한 적 없음)** | PII(팀원 성명/연락처/이메일), 임베디드 이미지 186장 미검수 | `[공개 보류]`(원본 폴더에만 존재) |
| 회의록 16종, 개인 매뉴얼 4종, 논문조사 자료 | **미포함** | 동일 사유(PII, 미검수) | `[공개 보류]` |
| 시연영상 2건(mp4), Vrew 프로젝트 2건 | **미포함** | 얼굴/음성 미검수 | `[공개 보류]` |
| Dataset (AI Hub/안심존) | **미포함(애초에 없음)** | 재배포 가능 여부 불명, 병원 폐쇄망 자산 | `[공개 제외]` |
| 최종 4/8클래스 weight | **미포함(애초에 없음)** | 실물 없음, 재현 불가 | `[공개 제외]`(없음) |

## 이번 단계로 더 이상 blocker가 아닌 항목
Public Repository에 아예 포함하지 않기로 확정했으므로, 아래는 **현재 Public 전환의 blocker가 아니다**(단, 사용자가 나중에 source-snapshot이나 보고서 이미지를 추가로 공개하고 싶다면 그때 다시 확인 필요):
- `original/source-snapshot`의 원 GitHub 소유권
- 최종보고서 이미지 186장 검수
- 시연영상 2건의 얼굴/음성 검수
- `original/source-snapshot/README.md` 공개 여부

## 사용자 공개 승인 상태 (6단계, 현재 대화 기준으로 확정)

| 항목 | 상태 |
|---|---|
| 팀원 4명의 GitHub 공개 동의 | ✅ **사용자 확인 완료** |
| 학교/수업 산출물 공개 정책 | ✅ **사용자 확인 완료** — 문제없음 |
| LICENSE 적용에 대한 팀 동의 | ✅ **사용자 확인 완료** (단, 구체적 LICENSE 종류는 아직 미선택 — LICENSE 파일 미생성 유지) |
| 향후 Git author 이름/이메일 공개 허용 | ✅ **사용자 확인 완료** (실제 Git author 값 설정은 다음 Git 초기화 단계에서 수행) |

위 4개 항목은 더 이상 Public 전환의 blocker가 아니다. **남은 사용자 결정사항은 구체적 LICENSE 종류 선택뿐이며, 이는 Git 초기화 자체의 blocker는 아니다.**
