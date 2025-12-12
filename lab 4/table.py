# --- table.py ---
from column import Column
from data_types import IntegerType
from row import Row

class Table:
    """Таблиця з підтримкою primary key."""
    def __init__(self, name, columns, db=None):
        self.name = name
        self.db = db
        self.rows = []
        self.next_id = 1

        # додаємо id, якщо користувач його не вказав
        if not any(col.name == "id" for col in columns):
            id_col = Column("id", IntegerType(), nullable=False, primary_key=True)
            columns.insert(0, id_col)

        self.columns = columns
        self.primary_key = next(
            (col.name for col in self.columns if col.primary_key), "id"
        )

    def insert(self, data):
        # додаємо автоматичний id, якщо немає
        if "id" not in data or data["id"] is None:
            data["id"] = self.next_id
            self.next_id += 1

        # перевірка на дублікати PK
        if any(r[self.primary_key] == data["id"] for r in self.rows):
            raise ValueError(f"Duplicate primary key value: {data['id']}")

        # валідація даних
        for col in self.columns:
            if col.name in data:
                col.validate(data[col.name])
            elif not col.nullable:
                raise ValueError(f"Missing value for column '{col.name}'")

        row = Row(self, data)
        self.rows.append(row)
        return row

    def select_all(self):
        return self.rows

    def find_by_id(self, row_id):
        for row in self.rows:
            if row["id"] == row_id:
                return row
        return None

    def update(self, row_id, updates):
        row = self.find_by_id(row_id)
        if not row:
            raise ValueError(f"Row with id={row_id} not found")

        for key, value in updates.items():
            row[key] = value
        return row

    def delete(self, row_id):
        row = self.find_by_id(row_id)
        if not row:
            raise ValueError(f"Row with id={row_id} not found")
        self.rows.remove(row)
