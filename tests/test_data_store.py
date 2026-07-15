import json

import pytest

from data_store import DataStore


def test_exists_false_when_no_file(tmp_path):
    store = DataStore(str(tmp_path / "missing.json"))
    assert store.exists() is False


def test_load_list_format(tmp_path):
    file_path = tmp_path / "data.json"
    records = [{"id": 1, "name": "a"}, {"id": 2, "name": "b"}]
    file_path.write_text(json.dumps(records), encoding="utf-8")

    store = DataStore(str(file_path))
    assert store.exists() is True
    assert store.load() == records


def test_load_records_key_format(tmp_path):
    file_path = tmp_path / "data.json"
    payload = {"records": [{"id": 1, "name": "a"}]}
    file_path.write_text(json.dumps(payload), encoding="utf-8")

    store = DataStore(str(file_path))
    assert store.load() == payload["records"]


def test_load_invalid_format_raises(tmp_path):
    file_path = tmp_path / "data.json"
    file_path.write_text(json.dumps({"foo": "bar"}), encoding="utf-8")

    store = DataStore(str(file_path))
    with pytest.raises(ValueError):
        store.load()


def test_last_modified_changes_after_update(tmp_path):
    import os

    file_path = tmp_path / "data.json"
    file_path.write_text("[]", encoding="utf-8")
    store = DataStore(str(file_path))
    first = store.last_modified()

    new_time = first + 10
    os.utime(str(file_path), (new_time, new_time))

    assert store.last_modified() == new_time
