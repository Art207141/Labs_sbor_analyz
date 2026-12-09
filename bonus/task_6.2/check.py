import pandas as pd
from pathlib import Path

base_dir = Path(__file__).parent
orders_file = base_dir / "orders.csv"
managers_file = base_dir / "managers.csv"

# Создаём две таблицы по 3 строки с повторяющимися ключами
orders = pd.DataFrame({
    "client_id": [1, 1, 2],
    "revenue": [100, 200, 300]
})
managers = pd.DataFrame({
    "client_id": [1, 1, 2],
    "manager": ["Анна", "Борис", "Вера"]
})

orders.to_csv(orders_file, index=False)
managers.to_csv(managers_file, index=False)

# Загружаем и объединяем
df_orders = pd.read_csv(orders_file)
df_managers = pd.read_csv(managers_file)
merged = pd.merge(df_orders, df_managers, on="client_id")

rows_before = len(df_orders)
rows_after = len(merged)
rev_before = int(df_orders["revenue"].sum())
rev_after = int(merged["revenue"].sum())

print("Результат merge:\n", merged)
print(f"\nСтрок до: {rows_before} -> Строк после: {rows_after}")
print(f"Выручка до: {rev_before} -> Выручка после: {rev_after}")

assert rows_before == 3 and rows_after == 5
assert rev_before == 600 and rev_after == 900
print("OK: все проверки пройдены!")
