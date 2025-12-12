# --- test_table.py ---
import pytest
from database import Database
from builders import TableBuilder
from data_types import StringType, IntegerType

@pytest.fixture
def users_table():
    db = Database("testdb")
    return (
        TableBuilder("users")
        .add_column("name", StringType(50))
        .add_column("age", IntegerType())
        .build(db)
    )

def test_insert_and_id(users_table):
    r1 = users_table.insert({"name": "Анна", "age": 20})
    r2 = users_table.insert({"name": "Марія", "age": 22})
    assert r1.id == 1
    assert r2.id == 2
    assert r1["id"] == 1
    assert len(users_table.select_all()) == 2

def test_find_update_delete(users_table):
    row = users_table.insert({"name": "Оля", "age": 25})
    found = users_table.find_by_id(row.id)
    assert found["name"] == "Оля"

    users_table.update(row.id, {"age": 26})
    assert users_table.find_by_id(row.id)["age"] == 26

    users_table.delete(row.id)
    assert users_table.find_by_id(row.id) is None

def test_duplicate_id(users_table):
    users_table.insert({"id": 10, "name": "Анна", "age": 20})
    with pytest.raises(ValueError):
        users_table.insert({"id": 10, "name": "Іра", "age": 21})
