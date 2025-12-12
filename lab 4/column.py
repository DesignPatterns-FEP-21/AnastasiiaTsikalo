# --- columns.py ---
class Column:
    """Опис однієї колонки таблиці."""
    def __init__(self, name, data_type, nullable=True, primary_key=False):
        self.name = name
        self.data_type = data_type
        self.nullable = nullable
        self.primary_key = primary_key

    def validate(self, value):
        if value is None and not self.nullable:
            raise ValueError(f"Column '{self.name}' cannot be NULL")
        if value is not None:
            self.data_type.validate(value)
        return True
