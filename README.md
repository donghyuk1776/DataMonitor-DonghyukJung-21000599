# 데이터 모니터링 Tool (PoC)

로컬 JSON 파일에 저장된 데이터의 현재 상태를 콘솔에서 실시간으로 조회하는 관리자용 CLI 도구입니다.

## 주요 기능

- JSON 파일(리스트 또는 `{"records": [...]}` 형식)을 데이터 저장소로 사용
- 파일 변경을 감지(polling)하여 변경 시점에 콘솔 화면을 갱신
- 데이터를 표 형태로 정렬하여 출력

## 설치

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

의존성은 테스트 실행용 `pytest`뿐이며, 도구 자체는 Python 표준 라이브러리만 사용합니다.

## 실행 방법

```bash
python monitor.py sample_data.json
```

- `--interval` 옵션으로 폴링 주기(초)를 지정할 수 있습니다. (기본값 1초)

```bash
python monitor.py sample_data.json --interval 2
```

실행 중 `sample_data.json` 파일 내용을 수정하고 저장하면, 다음 폴링 시점에 콘솔 화면이 자동으로 갱신됩니다. 종료하려면 `Ctrl+C`를 누릅니다.

## 데이터 파일 형식

```json
[
  {"id": 1, "name": "sensor-01", "status": "OK", "value": 23.5},
  {"id": 2, "name": "sensor-02", "status": "WARN", "value": 41.2}
]
```

또는:

```json
{
  "records": [
    {"id": 1, "name": "sensor-01", "status": "OK", "value": 23.5}
  ]
}
```

## 테스트 실행

```bash
pytest
```

`DataStore`의 파일 읽기/변경 감지 로직과 `monitor`의 테이블 포맷/렌더링 로직을 검증합니다.

## 프로젝트 구조

```
CLAUDE.md         프로젝트 요구사항 명세
data_store.py     JSON 파일 저장소 읽기 로직
monitor.py        실시간 모니터링 CLI 및 출력 포맷 로직
sample_data.json  샘플 데이터 파일
tests/            pytest 테스트 코드
requirements.txt  개발/테스트 의존성
```
