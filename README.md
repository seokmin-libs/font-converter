# Font Converter

OTF 폰트 파일을 WOFF2 형식으로 변환하는 Python 스크립트입니다.

## 요구사항

- Python 3.12 이상
- [uv](https://github.com/astral-sh/uv) (Python 패키지 관리자)

## 설치

### 1. uv 설치

uv가 설치되어 있지 않다면 다음 명령어로 설치하세요:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. 프로젝트 의존성 설치

프로젝트 루트 디렉토리에서 다음 명령어를 실행하세요:

```bash
uv sync
```

이 명령어는 가상환경(`.venv`)을 생성하고 필요한 패키지(fonttools)를 설치합니다.

## 사용 방법

### 기본 사용법

`font` 폴더에 있는 모든 OTF 파일을 WOFF2로 변환:

```bash
uv run python main.py
```

### 코드에서 직접 사용

`main.py` 파일을 열어 변환할 폴더 경로를 수정할 수 있습니다:

```python
# 사용 예시
convert_otf_to_woff2("font")  # "font" 폴더의 모든 OTF 파일 변환
```

다른 폴더를 지정하려면:

```python
convert_otf_to_woff2("경로/폴더명")
```

## 프로젝트 관리 (uv 사용법)

### 의존성 동기화

```bash
uv sync
```

`pyproject.toml`에 정의된 의존성을 읽어 가상환경을 생성하고 패키지를 설치합니다.

### 새 패키지 추가

```bash
uv add 패키지명
```

예시:
```bash
uv add requests
```

### 패키지 제거

```bash
uv remove 패키지명
```

### 가상환경에서 스크립트 실행

```bash
uv run python main.py
```

### 가상환경 활성화 (선택사항)

```bash
source .venv/bin/activate
```

활성화 후 일반 Python 명령어를 사용할 수 있습니다:
```bash
python main.py
```

## 프로젝트 구조

```
font-converter/
├── font/              # 변환할 OTF 파일이 있는 폴더
├── main.py           # 메인 스크립트
├── pyproject.toml    # 프로젝트 설정 및 의존성
└── README.md         # 이 파일
```

## 동작 방식

1. 지정된 폴더에서 모든 `.otf` 파일을 찾습니다
2. 각 OTF 파일을 WOFF2 형식으로 변환합니다
3. 변환된 파일은 원본 파일과 같은 위치에 `.woff2` 확장자로 저장됩니다
4. 변환 성공/실패 메시지를 출력합니다

## 예시

`font` 폴더에 `Pretendard-Regular.otf` 파일이 있다면:
- 변환 후: `Pretendard-Regular.woff2` 파일이 생성됩니다

## 문제 해결

### 폴더가 존재하지 않는다는 오류
- 변환할 폴더 경로가 올바른지 확인하세요
- `main.py`의 `convert_otf_to_woff2()` 함수에 전달하는 경로를 확인하세요

### 변환할 OTF 파일이 없다는 메시지
- 지정한 폴더에 `.otf` 확장자를 가진 파일이 있는지 확인하세요

### 패키지 설치 오류
- Python 버전이 3.12 이상인지 확인하세요: `python --version`
- uv가 올바르게 설치되었는지 확인하세요: `uv --version`

