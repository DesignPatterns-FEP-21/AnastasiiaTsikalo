# --- builders.py ---
from column import Column
from table import Table

class TableBuilder:
    """Покрокове створення таблиці."""
    def __init__(self, name):
        self.name = name
        self.columns = []

    def add_column(self, name, data_type, nullable=True, primary_key=False):
        col = Column(name, data_type, nullable, primary_key)
        self.columns.append(col)
        return self

    def build(self, db=None):
        table = Table(self.name, self.columns, db)
        if db:
            db.add_table(table)
        return table
