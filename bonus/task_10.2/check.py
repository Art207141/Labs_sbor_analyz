import numpy as np
import pandas as pd
from scipy import stats
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.csv"

# 1. Генерируем 10 000 чисел, точно стандартизируем (mean=0, std=1) и сдвигаем на 0.05
rng = np.random.default_rng(42)
raw = rng.normal(0, 1, 10000)
x = (raw - np.mean(raw)) / np.std(raw, ddof=1)
y = x + 0.05

df = pd.DataFrame({"x": x, "y": y})
df.to_csv(data_file, index=False)

# 2. Загружаем и проверяем
loaded = pd.read_csv(data_file)
x, y = loaded["x"].to_numpy(), loaded["y"].to_numpy()

t_stat, p_val = stats.ttest_ind(y, x)
# Cohen's d для двух выборок с одинаковым std = 1.0:
pooled_std = np.sqrt((np.std(x, ddof=1)**2 + np.std(y, ddof=1)**2) / 2)
cohens_d = (np.mean(y) - np.mean(x)) / pooled_std

# Перевод в деньги (бизнес-сценарий: средний чек 2000 руб., sd = 500 руб., 100 000 заказов/год)
check_sd = 500.0
orders_per_year = 100_000
rub_per_order = cohens_d * check_sd
rub_per_year = rub_per_order * orders_per_year

print(f"n = {len(x)}")
print(f"p-value:   {p_val:.6e}")
print(f"Cohen's d: {cohens_d:.4f}")
print(f"Прирост на 1 заказ: {rub_per_order:.2f} руб.")
print(f"Годовой эффект (на 100 000 заказов): {rub_per_year:,.0f} руб.")

assert len(x) == 10000
assert p_val < 0.001, "p-value должно быть меньше 0.001"
assert round(cohens_d, 4) == 0.0500
print("OK: все проверки пройдены!")
