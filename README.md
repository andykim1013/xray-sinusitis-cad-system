<h1 align="center">X-ray Sinusitis CAD</h1>

<p align="center">부비동염 분류 결과와 판단 근거를 함께 보여주는 웹 시제품</p>

<img src="docs/readme/banner.png" width="100%" alt="X-ray Sinusitis CAD: 부비동염 분류 결과와 판단 근거를 함께 보여주는 웹 시제품">

<p align="center">
<img src="docs/readme/tech/python.svg" alt="Python">
<img src="docs/readme/tech/tensorflow.svg" alt="TensorFlow">
<img src="docs/readme/tech/flask.svg" alt="Flask">
<img src="docs/readme/tech/opencv.svg" alt="OpenCV">
<img src="docs/readme/tech/scikit-learn.svg" alt="scikit-learn">
<img src="docs/readme/tech/numpy.svg" alt="NumPy">
<img src="docs/readme/tech/jupyter.svg" alt="Jupyter">
<img src="docs/readme/tech/html.svg" alt="HTML">
<img src="docs/readme/tech/javascript.svg" alt="JavaScript">
</p>

> [!IMPORTANT]
> 교육·연구용 시제품입니다. 의료기기가 아니며 실제 진단에 쓸 수 없습니다.

## 한눈에 보기

<table>
<tr><th width="100" align="left">개요</th><td width="800">부비동 X-ray를 올리면 염증 소견을 4가지 또는 8가지로 분류하고, 확률과 판단 위치를 함께 보여주는 웹 시제품입니다</td></tr>
<tr><th width="100" align="left">기간</th><td width="800">2025.09 ~ 2025.12</td></tr>
<tr><th width="100" align="left">팀</th><td width="800">4명</td></tr>
<tr><th width="100" align="left">내 역할</th><td width="800">CM(형상관리), Flask 웹 화면, 의료진·환자 모드, 확률 그래프, 상담 챗봇 시제품</td></tr>
<tr><th width="100" align="left">결과</th><td width="800">업로드부터 근거 확인, 상담까지 한 화면으로 연결</td></tr>
</table>

<p align="center">
<a href="#1-왜-만들었나">왜 만들었나</a> ·
<a href="#2-무엇을-하나">무엇을 하나</a> ·
<a href="#3-어떻게-만들었나">어떻게 만들었나</a> ·
<a href="#4-무엇을-얻었나">무엇을 얻었나</a> ·
<a href="#실행-방법">실행 방법</a>
</p>

## 1. 왜 만들었나

부비동염은 판독하는 의사마다 기준이 다를 수 있고, 표준으로 삼을 데이터도 부족합니다.

AI가 "왼쪽 혼탁"이라고 결과만 내놓아도 문제는 남습니다. **왜 그렇게 판단했는지 모르면 믿기도, 의심하기도 어렵기 때문입니다.**

**목표**

- 분류 결과에 확률과 위치를 붙여 판단 근거를 보여준다
- 의료진과 환자에게 각각 맞는 화면을 제공한다
- 결과를 이해하기 쉽게 질문하고 답을 받을 수 있게 한다

## 2. 무엇을 하나

| 기능 | 설명 | 담당 |
|---|---|:---:|
| X-ray 업로드 | 파일을 확인하고 4클래스·8클래스 모델 중 선택 | 나 |
| 의료진·환자 모드 | 상세 수치 화면과 쉬운 설명 화면을 전환 | 나 |
| 확률 그래프 | 클래스별 확률을 Chart.js 막대그래프로 표시 | 나 |
| 상담 챗봇 | 진단 결과를 바탕으로 답변 | 나 |
| 분류 모델 | DenseNet121 기반 분류 | 팀 |
| 주의 영역 표시 | Grad-CAM과 좌우 부비동 영역 분석 | 팀 |

| 업로드와 모델 선택 | 결과와 판단 근거 |
|:---:|:---:|
| <img src="docs/readme/upload.png" width="430" alt="X-ray 업로드와 모델 선택 화면"> | <img src="docs/readme/result.png" width="430" alt="판별 결과와 클래스별 확률 화면"> |

<sub>의료 영상과 병원 이름은 가렸습니다.</sub>

## 3. 어떻게 만들었나

### 전체 흐름

```mermaid
flowchart LR
    A[X-ray 업로드<br/>모델 선택] --> B[Flask<br/>/predict]
    B --> C{이미지로<br/>열리나?}
    C -->|아니오| D[빈 결과 화면]
    C -->|예| E[전처리<br/>모델 입력에 맞춤]
    E --> F[DenseNet121<br/>4 / 8클래스]
    F --> G[좌우 부비동<br/>밝기 분석]
    F --> H[Grad-CAM]
    G --> I[결과 화면<br/>확률 · 위치 · 점수]
    H --> I
    I --> J[상담 챗봇<br/>/api/chat]
```

| 8클래스 | 왼쪽 | 오른쪽 |
|---|---|---|
| 점막 비후 | Left-Mucosal | Right-Mucosal |
| 공기-액체층 | Left-Air fluid | Right-Air fluid |
| 혼탁 | Left-Haziness | Right-Haziness |

여기에 정상(Normal)과 양쪽(Both)을 더해 8가지입니다.

### 핵심 구현

- **모델에 맞춰 바뀌는 전처리**: 모델의 입력 형태를 읽어 흑백(1채널)과 컬러(3채널)를 자동으로 맞춥니다.
- **멈추지 않는 업로드**: 파일이 없거나, 이름이 비었거나, 이미지가 아닐 때도 오류 화면 대신 빈 결과 화면을 보여줍니다.
- **최종 판정과 모델 확률은 다를 수 있음**: 모델이 양쪽(Both)으로 봐도 좌우 밝기 차이가 크면 한쪽으로 다시 분류합니다. 위 화면에서 그래프는 Both가 가장 높은데 판정은 Left-Haziness인 이유입니다.

### 가장 크게 고민한 문제: 이미 만들어진 모델에 합류하기

<table>
<tr><th width="100" align="left">문제</th><td width="800">프로젝트 중간에 합류했는데, 이미 만들어진 모델의 구조를 파악하느라 웹 개발이 일주일 가까이 밀렸습니다</td></tr>
<tr><th width="100" align="left">해결</th><td width="800">모델마다 코드를 따로 고치지 않도록, 입력 형태를 읽어 전처리를 맞추고 화면에서 모델을 고르게 했습니다</td></tr>
<tr><th width="100" align="left">이후</th><td width="800">기존 시스템에 합류할 때는 구조를 파악하는 시간도 일정에 넣습니다</td></tr>
</table>

## 4. 무엇을 얻었나

| 항목 | 상태 |
|---|---|
| 웹 화면과 API | 2026년에 다시 실행해 주요 경로의 정상 응답 확인 |
| 4클래스 정확도 | 약 90~93% (당시 최종보고서 기록) |
| 8클래스 정확도 | 97.84% (당시 최종보고서 기록) |

> [!WARNING]
> 정확도는 **2025년 보고서에 적힌 값**입니다. 학습된 모델과 데이터가 남아 있지 않아 다시 확인하지 못했습니다.

### 한계

- 모델 파일이 없어 지금은 화면과 챗봇만 실행됩니다. 실제 분류와 Grad-CAM은 동작하지 않습니다.
- 이 저장소의 챗봇은 **정해진 규칙으로 답합니다.** 외부 AI를 호출하지 않습니다.
- 환자용 설명이 진단처럼 읽힐 수 있어 문구를 더 다듬어야 합니다.

### 배운 점

AI 결과를 보여주는 화면은 답만 크게 띄우는 곳이 아니라, **사용자가 그 답을 의심해 볼 수 있게 돕는 곳**이어야 했습니다.

## 실행 방법

```powershell
git clone https://github.com/andykim1013/xray-sinusitis-cad-system.git
cd xray-sinusitis-cad-system/runtime-reconstruction
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements/webapp.txt
python app.py
```

<http://localhost:5002>로 접속합니다. 시험할 때는 실제 환자 영상을 쓰지 마세요.

## 폴더 구조

```text
runtime-reconstruction/    바로 실행할 수 있는 웹 앱
restored-from-report/      최종보고서에서 되살린 원본 코드 (웹, 학습)
original/                  2025년 원본: 중간 실험 노트북, 화면 변천, 설계도
docs/                      복원 과정과 검증 기록
evidence/                  복원 코드의 근거
```

## 이 저장소의 코드는 어디서 왔나

최종 코드 파일이 남아 있지 않아 **최종보고서에 실린 코드를 그대로 옮겨 되살렸습니다.** 없는 기능을 새로 만들어 원본처럼 넣지 않았습니다.

[출처 분류](docs/provenance.md) · [실행 검증](docs/runtime-verification.md) · [빠진 구성요소](docs/missing-components.md) · [공개 범위](docs/publication-scope.md)

학습에는 AI Hub 데이터를 사용했으며, 데이터와 의료 영상은 이 저장소에 없습니다.
