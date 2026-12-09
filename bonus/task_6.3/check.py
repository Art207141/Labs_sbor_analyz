import pandas as pd
import numpy as np
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.csv"

# Создаём таблицу: у второго заказа пропущена скидка (disc), но есть выручка (rev)
df = pd.DataFrame({
    "cat": ["A", "A", "B"],
    "rev": [100.0, 200.0, 300.0],
    "disc": [10.0, np.nan, 30.0]
})
df.to_csv(data_file, index=False)

df_loaded = pd.read_csv(data_file)

# Порядок 1 (правильный): сначала groupby, затем dropna (по необходимости)
res_groupby_first = df_loaded.groupby("cat")["rev"].mean()

# Порядок 2 (ошибочный): сначала dropna по всей таблице, затем groupby
res_dropna_first = df_loaded.dropna().groupby("cat")["rev"].mean()

diff = res_groupby_first - res_dropna_first

print("1) Сначала groupby -> mean('rev'):\n", res_groupby_first.to_dict())
print("2) Сначала dropna  -> groupby -> mean('rev'):\n", res_dropna_first.to_dict())
print("Разница (diff):\n", diff.to_dict())

assert not res_groupby_first.equals(res_dropna_first), "Результаты должны различаться"
assert res_groupby_first["A"] == 150.0 and res_dropna_first["A"] == 100.0
print("OK: все проверки пройдены!")
