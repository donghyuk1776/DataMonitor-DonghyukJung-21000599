import json
import os
from typing import Any, Dict, List


class DataStore:
    """JSON 파일 기반 데이터 저장소를 읽어오는 클래스"""

    def __init__(self, file_path: str):
        self.file_path = file_path

    def exists(self) -> bool:
        return os.path.isfile(self.file_path)

    def last_modified(self) -> float:
        return os.path.getmtime(self.file_path)

    def load(self) -> List[Dict[str, Any]]:
        with open(self.file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, dict):
            if "records" not in data:
                raise ValueError(
                    "데이터 형식이 올바르지 않습니다. 리스트 또는 records 키를 가진 객체여야 합니다."
                )
            data = data["records"]

        if not isinstance(data, list):
            raise ValueError(
                "데이터 형식이 올바르지 않습니다. 리스트 또는 records 키를 가진 객체여야 합니다."
            )

        return data
