# Missing Components

이 저장소를 실제로 빌드/실행하기 위해 필요하지만 원본 폴더 어디에도 실물로 남아있지 않은 요소 목록. **이번 단계에서는 어느 것도 새로 생성하지 않았다.**

| 컴포넌트 | 실제 존재를 확인할 근거 | 현재 실물 존재 여부 | 실행 영향 | 향후 처리 |
|---|---|---|---|---|
| `utils/roi.py` | ~~최종보고서 함수명 언급만~~ → **2단계 재추출 결과 부록#6에 전체 코드 원문 확인, 이미 복원 완료**(`restored-from-report/webapp/utils/roi.py`) | ✅ 문서 원문으로 복원됨 | 없음(복원 완료) | 대상에서 제외(이미 해결) |
| `model/ckpt_best.h5` (8클래스 최종 weight) | app.py 코드에서 `keras.models.load_model('model/ckpt_best.h5', ...)`로 명시적 참조 | ❌ 없음 | `predict()`에서 8클래스 모델 로딩 실패 → 서버는 뜨나 예측 불가 | **재현 불가** — 안심존 데이터 없이는 동일 가중치 재현 불가능. 재학습으로 "복원"했다고 표현 금지 |
| `model/model(11.11)/4class model.h5` | app.py 코드에서 경로 참조 | ❌ 없음 | 4클래스 예측 실패 | 재현 불가 |
| `model/model(11.11)/4class mata model.h5` (typo, "meta"의 오탈자로 추정) | app.py 코드에서 custom_objects 경로로 참조 | ❌ 없음 | fallback 경로도 실패 | 재현 불가 |
| `model/model(11.11)/8class mata model.json`, `4class model_meta.json` | app.py 코드에서 클래스명 메타데이터 로딩 경로로 참조 | ❌ 없음 | 클래스명이 기본값(`_default_class_names_8/4`)으로 대체됨(코드 자체에 fallback 있음) | 재현 불가, 단 fallback으로 실행 자체는 영향 적음 |
| Dataset (AI Hub 부비동 X-ray, 안심존 경로 `/tf/KYUH_data/64/`) | 학습 스크립트 `BASE_IMG_DIR = '/tf/KYUH_data/64/'`, 최종보고서 4-1.1절 "안심존 데이터" 설명 | ❌ 원본 폴더에도 없음(정상 — 병원 폐쇄망 자산) | 학습 재현 불가 | GitHub에 포함하지 않음. 재배포 가능 여부 문서에 미기재 |
| `test_basic.html` | app.py `/test` 라우트에서 `open('test_basic.html', ...)` 참조 | ❌ 없음 | `/test` 라우트 접근 시 FileNotFoundError | 최종 범위 미구현으로 추정(배포 전 점검용 언급) |
| `login.html` | app.py `/logout` 라우트 내 `render_template('login.html') if False else ...`(죽은 분기) | ❌ 없음 | 없음(분기 자체가 항상 False라 도달 불가) | 애초에 미구현 기능으로 판단, 재구현 불필요 |
| requirements.txt / 의존성 버전 명세 | 없음(정확한 버전 언급 문서 어디에도 없음) | ❌ | 재현 환경 구성 불가 | **이번 단계에서 생성하지 않음.** 3단계에서 호환성 검토 후 `[신규 재구성]`으로 작성 예정 |

## 분류: 반드시 재구현 / 선택 재구현 / 재현 불가 / 최종 범위 미구현

| 컴포넌트 | 분류 |
|---|---|
| 최종 8/4클래스 weight 파일 | **재현 불가** |
| Dataset | **재현 불가**(원천적으로 반출 대상 아님) |
| `test_basic.html` | 최종 범위 미구현(점검용, 선택 재구현 가능) |
| `login.html` | 최종 범위 미구현(죽은 코드, 재구현 불필요) |
| requirements.txt | 선택 재구현(3단계에서 `[신규 재구성]`으로) |
| `utils/roi.py` | ~~반드시 재구현~~ → **해당 없음(문서 원문 복원 완료)** |

## Dataset path inventory (경로만 기록, dataset 자체는 미포함)
- `/tf/KYUH_data/64/` (학습 스크립트 `BASE_IMG_DIR`)
- `./data` (Jupyter Notebook 7개 공통, 환경변수 `SINUS_XRAY_ROOT` fallback)

두 경로 모두 실제 dataset을 복사·생성·재배포하지 않았으며, 앞으로도 하지 않는다.
