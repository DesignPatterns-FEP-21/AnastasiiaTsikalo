# --- row.py ---
class Row:
    """Один рядок таблиці."""
    def __init__(self, table, data):
        self.table = table
        self.data = data
        self.id = data.get("id")

    def __getitem__(self, key):
        return self.data.get(key)

    def __setitem__(self, key, value):
        if key not in [col.name for col in self.table.columns]:
            raise KeyError(f"Unknown column '{key}'")
        column = next(col for col in self.table.columns if col.name == key)
        column.validate(value)
        self.data[key] = value
        if key == "id":
            self.id = value

    def __repr__(self):
        return f"Row({self.data})"
