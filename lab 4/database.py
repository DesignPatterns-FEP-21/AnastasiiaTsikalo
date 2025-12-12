# --- database.py ---
class Database:
    """Проста база даних із таблицями."""
    def __init__(self, name):
        self.name = name
        self.tables = {}

    def add_table(self, table):
        if table.name in self.tables:
            raise ValueError(f"Table '{table.name}' already exists")
        self.tables[table.name] = table

    def get_table(self, name):
        return self.tables.get(name)

    def __repr__(self):
        return f"Database({self.name}, tables={list(self.tables.keys())})"
