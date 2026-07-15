import json

from data_store import DataStore
from monitor import format_table, render


def test_format_table_empty():
    assert format_table([]) == "(저장된 데이터가 없습니다)"


def test_format_table_with_records():
    records = [{"id": 1, "name": "apple"}, {"id": 2, "name": "b"}]
    table = format_table(records)
    lines = table.splitlines()

    assert lines[0].startswith("id")
    assert "apple" in table
    assert len(lines) == 4  # header + separator + 2 rows


def test_render_includes_file_path_and_count(tmp_path):
    file_path = tmp_path / "data.json"
    file_path.write_text(json.dumps([{"id": 1, "name": "a"}]), encoding="utf-8")
    store = DataStore(str(file_path))

    output = render(store, store.last_modified())

    assert str(file_path) in output
    assert "레코드 수: 1" in output
