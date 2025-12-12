# --- main.py ---
from database import Database
from builders import TableBuilder
from data_types import StringType, IntegerType

def main():
    db = Database("MyDB")

    # створюємо таблицю користувачів
    users = (
        TableBuilder("users")
        .add_column("name", StringType(50), nullable=False)
        .add_column("age", IntegerType(), nullable=False)
        .build(db=db)
    )

    # додаємо дані
    u1 = users.insert({"name": "Анна", "age": 20})
    u2 = users.insert({"name": "Марія", "age": 22})

    print("Усі користувачі:")
    for row in users.select_all():
        print(row)

    print("\nЗнайти користувача з id=1:")
    print(users.find_by_id(1))

    print("\nОновлюємо вік користувача з id=2:")
    users.update(2, {"age": 23})
    print(users.find_by_id(2))

    print("\nВидаляємо користувача з id=1:")
    users.delete(1)
    for row in users.select_all():
        print(row)

if __name__ == "__main__":
    main()
