import argparse
import os
import sys
import time
from typing import Any, Dict, List

from data_store import DataStore

CLEAR_COMMAND = "cls" if os.name == "nt" else "clear"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def format_table(records: List[Dict[str, Any]]) -> str:
    if not records:
        return "(저장된 데이터가 없습니다)"

    columns = list(records[0].keys())
    widths = {
        col: max(len(col), max(len(str(r.get(col, ""))) for r in records))
        for col in columns
    }

    header = " | ".join(col.ljust(widths[col]) for col in columns)
    separator = "-+-".join("-" * widths[col] for col in columns)
    rows = [
        " | ".join(str(r.get(col, "")).ljust(widths[col]) for col in columns)
        for r in records
    ]
    return "\n".join([header, separator, *rows])


def render(store: DataStore, timestamp: float) -> str:
    records = store.load()
    lines = [
        f"[데이터 모니터링] {store.file_path}",
        f"최근 갱신: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))}",
        f"레코드 수: {len(records)}",
        "",
        format_table(records),
    ]
    return "\n".join(lines)


def run(file_path: str, interval: float = 1.0) -> None:
    store = DataStore(file_path)
    last_mtime = None

    while True:
        if not store.exists():
            print(f"파일을 찾을 수 없습니다: {file_path}")
            time.sleep(interval)
            continue

        mtime = store.last_modified()
        if mtime != last_mtime:
            os.system(CLEAR_COMMAND)
            print(render(store, mtime))
            last_mtime = mtime

        time.sleep(interval)


def main() -> None:
    parser = argparse.ArgumentParser(description="데이터 저장소 실시간 모니터링 도구")
    parser.add_argument("file", help="모니터링할 JSON 데이터 파일 경로")
    parser.add_argument(
        "--interval", type=float, default=1.0, help="폴링 주기(초), 기본값 1초"
    )
    args = parser.parse_args()

    try:
        run(args.file, args.interval)
    except KeyboardInterrupt:
        print("\n모니터링을 종료합니다.")


if __name__ == "__main__":
    main()
