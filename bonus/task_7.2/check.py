import pandas as pd
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "orders.csv"

# 9 заказов (по 3 в каждой категории), скидка везде ровно 20% от цены
df = pd.DataFrame({
    "category": ["Техника"] * 3 + ["Одежда"] * 3 + ["Книги"] * 3,
    "price": [1000] * 3 + [600] * 3 + [400] * 3,
    "cost": [850] * 3 + [200] * 3 + [100] * 3,
    "discount_rate": [0.20] * 9
})
df.to_csv(data_file, index=False)

# Загружаем и считаем выручку и прибыль
orders = pd.read_csv(data_file)
orders["revenue"] = orders["price"] * (1 - orders["discount_rate"])
orders["profit"] = orders["revenue"] - orders["cost"]

summary = orders.groupby("category")[["revenue", "profit"]].sum()
rank_rev = summary["revenue"].sort_values(ascending=False).index.tolist()
rank_prof = summary["profit"].sort_values(ascending=False).index.tolist()

print("Сводка по категориям:\n", summary)
print("\nРейтинг по выручке:", rank_rev)
print("Рейтинг по прибыли:", rank_prof)

assert len(orders) == 9
assert rank_rev != rank_prof, "Рейтинги должны различаться"
assert rank_rev[0] == "Техника" and rank_prof[-1] == "Техника"
print("OK: все проверки пройдены!")
