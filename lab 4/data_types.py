from datetime import datetime

class DataType:
    """Базовий тип даних."""
    def validate(self, value):
        raise NotImplementedError


class IntegerType(DataType):
    def validate(self, value):
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")
        return True


class StringType(DataType):
    def __init__(self, max_length=255):
        self.max_length = max_length

    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError(f"Expected str, got {type(value).__name__}")
        if len(value) > self.max_length:
            raise ValueError(f"String too long (max {self.max_length})")
        return True


class DateType(DataType):
    """Тип даних для дати у форматі dd:mm:yyyy."""
    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError(f"Expected str in format dd:mm:yyyy, got {type(value).__name__}")

        try:
            datetime.strptime(value, "%d:%m:%Y")
        except ValueError:
            raise ValueError("Invalid date format, expected dd:mm:yyyy")

        return True
