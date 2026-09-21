# Report Code Manifest

최종보고서(`1조_최종보고서 .hwpx`, 부록#6 "소스 코드")에서 복원한 각 코드 블록의 추출 근거. 개인정보(성명·연락처·학번)는 포함하지 않음.

**추출 방법**: `Contents/section0.xml`(HWPX 내부 XML)을 `xml.etree.ElementTree`로 파싱하여 `<hp:t>` 텍스트 런(run)만 순서대로 수집(`extraction type = selectable text`). 스크린샷/이미지에서 OCR로 추출한 것이 아니라, 문서에 실제로 선택·복사 가능한 텍스트로 존재하는 코드만 대상으로 함.

**페이지 번호 관련 주의**: HWPX의 `section0.xml`은 페이지 경계 정보를 직접 담고 있지 않아(연속 텍스트 스트림), 정확한 인쇄 페이지 번호는 기술적으로 신뢰성 있게 확인할 수 없다. 따라서 아래 표의 "위치"는 **extraction 파일 내 라인 범위**로만 기록하며, 보고서 페이지 번호는 `page not reliably resolved`로 표기한다.

| 복원 파일 | 보고서 원문 제목 | extraction 라인 범위 | 보고서 페이지 | 언어 | line count | SHA256 |
|---|---|---|---|---|---|---|
| `restored-from-report/training/report_training_pipeline.py` | "부비동 딥러닝 코드(안심존)" | 2604–3002 | page not reliably resolved (부록#6 앞부분으로 추정) | Python | 399 | `a3d1fb85fa29fb7589a62a567509d4271bb9ba676afffae9c7a294eb503854f7` |
| `restored-from-report/webapp/templates/index.html` | "외부 UI 코드(index.HTML)" | 3004–3671 | page not reliably resolved | HTML/CSS/JS | 668 | `e5c56af0b80b41415ea502183a182d30484609c15843f99382da6250dd0bac68` |
| `restored-from-report/webapp/utils/gradcam.py` | "- gradcam,py 코드"(원문 그대로, 쉼표 오탈자 포함) | 3673–3724 | page not reliably resolved | Python | 52 | `f93f7e0e40c1bdf56393a42a704abc20b9a405adaa993479ae17e7579ac07cf9` |
| `restored-from-report/webapp/utils/guided_backprop.py` | "- guided_backprop.py 코드" | 3726–3769 | page not reliably resolved | Python | 44 | `a441667d0b456cdf7fbd41db920112259791a10144159818f1649d1c72107bab` |
| `restored-from-report/webapp/utils/guided_gradcam.py` | "- guided_gradcam.py 코드" | 3771–3824 | page not reliably resolved | Python | 54 | `73e04ad75e67cbeae55af6d7d23c70e76f5b4ff825af88d74556cba2bd0e7d1e` |
| `restored-from-report/webapp/utils/preprocess.py` | "- preprocess.py 코드" | 3826–3868 | page not reliably resolved | Python | 43 | `ab3961415e726c485b8b97c68155992a34101659026e688abf95678445849a93` |
| `restored-from-report/webapp/utils/roi.py` | "- roi.py 코드" | 3870–4398 | page not reliably resolved | Python | 529 | `ef44b21352decd5e48b560f185e3a1acce0a276714f64c8956c2197da140c3a8` |
| `restored-from-report/webapp/app.py` | "- app.py 코드" | 4400–5052 | page not reliably resolved (목차상 127페이지 부록#6 범위 내) | Python | 653 | `53b7eb2e50266b9e83d541e5471fb8fad04236f60f128e49a35b6c6ce1201038` |
| `restored-from-report/reference-only/app_broken.py` | "- app_broken.py 코드" | 5054–5277(파일 끝) | page not reliably resolved | Python(손상 상태) | 224 | `3ae384ff04238ca3d41131423fe6b344c5d22c9c1b419cb3811c97e54215143f` |

## 원문 filename 명시 여부
- 보고서가 명시적으로 제목에 filename을 적어준 항목: `gradcam.py`, `guided_backprop.py`, `guided_gradcam.py`, `preprocess.py`, `roi.py`, `app.py`, `app_broken.py`, `index.HTML`
- **filename이 명시되지 않은 항목**: 학습 파이프라인(제목은 "부비동 딥러닝 코드(안심존)"이며 특정 .py 파일명이 없음) → `report_training_pipeline.py`라는 파일명은 **2026년 정리 과정에서 새로 부여**한 것이며, 코드 본문 자체는 100% 원문임.

## 최종보고서 원본 파일 정보 (원본 폴더에만 존재, 이번 작업폴더에는 미복사)
- 경로: `최종보고서 자료/1조_X-Ray 이미지 기반 부비동염 판별 시스템/1조_최종보고서 .hwpx`
- 크기: 32,612,711 bytes (약 31.1MB)
- SHA256: `7f4e9a0a4595ac7f5a04ec1c730ce904fa60114a022c06e7224d418027efd160`
