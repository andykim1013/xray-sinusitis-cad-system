# Model Assets — Contract (weight 파일이 아니라 "무엇이 필요하고 무엇이 없는지"에 대한 문서)

`runtime-reconstruction/model/README.md`의 근거 문서. 이 폴더는 어떤 weight/데이터 파일도 담고 있지 않으며, 이번 단계에서 새로 생성하지도 않았다.

## app.py가 기대하는 model asset

| 항목 | app.py 내 경로(원문 그대로, 오탈자 포함) | 클래스 수 | 용도 | 실제 파일 존재 여부 | Source of evidence |
|---|---|---|---|---|---|
| 8클래스 최종 weight | `model/ckpt_best.h5` | 8 | `keras.models.load_model('model/ckpt_best.h5', compile=False)` | ❌ 없음 | `restored-from-report/webapp/app.py` (문서 원문 복원) |
| 4클래스 최종 weight(1차 시도) | `model/model(11.11)/4class model.h5` | 4 | `keras.models.load_model(...)` | ❌ 없음 | 동일 |
| 4클래스 최종 weight(fallback 시도) | `model/model(11.11)/4class mata model.h5`(원문 오탈자, "meta"의 오기로 추정) | 4 | `custom_objects={'Conv2D': ...}`로 재시도 | ❌ 없음 | 동일 |
| 8클래스 메타 JSON | `model/model(11.11)/8class mata model.json` | - | `class_names_8` 오버라이드(선택적, 없으면 `_default_class_names_8` 사용) | ❌ 없음 | 동일 |
| 4클래스 메타 JSON | `model/model(11.11)/4class model_meta.json` | - | `class_names_4` 오버라이드(선택적) | ❌ 없음 | 동일 |

## 실물로 존재하는 유일한 weight

| 파일 | 위치 | 크기 | SHA256 | 이 weight가 report 최종 app.py의 `model/ckpt_best.h5` 또는 `4class model.h5`와 동일한가? |
|---|---|---|---|---|
| `LSG_model.h5` | `original/source-snapshot/model/LSG_model.h5` | 1,396,064 bytes | `332e6ca1f1751f1f6c230a72698c6c9884757afd98ffc98a6d2468b22e9b1d4d` | **확증 불가.** report 최종 app.py는 이 파일을 아예 참조하지 않는다(파일명이 다름). 오직 `app_broken.py`(참고용, 실행대상 아님)만 `model/LSG_model.h5`라는 동일 파일명을 참조한다. |

**따라서 `runtime-reconstruction/model/`에 `LSG_model.h5`를 복사하지 않았다.** 복사하더라도 report 최종 `app.py`가 기대하는 경로(`model/ckpt_best.h5`)와 일치하지 않아 그대로는 로드되지 않으며, source-snapshot 자체의 ownership도 미확정이기 때문이다.

## Dataset
- 학습 스크립트 경로: `/tf/KYUH_data/64/` (병원 안심존, 원본 폴더에도 없음)
- Notebook 공통 fallback: `./data`, 환경변수 `SINUS_XRAY_ROOT`
- **재배포 가능 여부가 문서 어디에도 명시되지 않았으므로, 재배포 가능하다고 가정하지 않는다.**

## Raw performance logs
- 최종보고서에 서술된 수치(4클래스 약 90~93%, 8클래스 97.84%)는 **어디에도 원시 학습 로그(csv, tensorboard, history 객체 pickle 등)로 남아있지 않다.**
- `runtime-reconstruction`의 `app.py`/`index.html` 코드 자체에는 이 수치들이 **하드코딩되어 있지 않음**(정적 검사로 확인) — 수치는 보고서 텍스트/이미지에만 존재.
- 따라서 `[report-stated value, not independently reproduced]`로만 취급하며, 재현/재계산을 시도하지 않았다.

## 결론
- **model 파일을 이번 단계에서 생성/복사하지 않았다.**(더미, zero-weight, fake metadata 전부 미생성)
- `runtime-reconstruction/model/`은 이 문서(및 동일 내용의 `README.md`)만 포함한 빈 계약 폴더로 유지된다.
