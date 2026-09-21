# model/ — Missing Asset Contract

**이 폴더에는 weight 파일이 없다.** 아래는 `../app.py`(문서 원문 복원)가 기대하는 model asset 목록이며, 실물 파일은 이번 단계에서 생성하지 않았다(더미/가짜/재학습 전부 금지).

| app.py가 기대하는 경로 | 클래스 수 | 실제 존재 |
|---|---|---|
| `model/ckpt_best.h5` | 8 | ❌ 없음 |
| `model/model(11.11)/4class model.h5` | 4 | ❌ 없음 |
| `model/model(11.11)/4class mata model.h5`(원문 오탈자 그대로) | 4 | ❌ 없음 |
| `model/model(11.11)/8class mata model.json` | - (클래스명 메타) | ❌ 없음 |
| `model/model(11.11)/4class model_meta.json` | - (클래스명 메타) | ❌ 없음 |

메타 JSON이 없어도 `app.py`는 코드 내 기본값(`_default_class_names_8`, `_default_class_names_4`)으로 fallback하므로 서버 시작에는 영향이 없다. weight가 없으면 `/predict`만 "모델을 찾을 수 없습니다" 안내 메시지로 graceful하게 응답한다(500 에러 아님).

`original/source-snapshot/model/LSG_model.h5`(실물 존재)는 위 경로와 파일명이 달라 그대로 사용할 수 없으며, source-snapshot 자체의 저장소 소유권도 미확정이라 이 폴더로 복사하지 않았다.

상세 근거: `../../docs/model-assets.md`
