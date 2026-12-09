import json
import numpy as np
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"

m = np.zeros((30, 3), dtype=int)
data_file.write_text(json.dumps({"matrix": m.tolist()}), encoding="utf-8")

loaded = json.loads(data_file.read_text(encoding="utf-8"))
m = np.array(loaded["matrix"])

shape_1d = m[:, 1].shape
shape_2d = m[:, 1:2].shape
print(f"Форма m[:, 1]:   {shape_1d}")
print(f"Форма m[:, 1:2]: {shape_2d}")

# 1. Присваивание (30,) в (30,) -> работает
m[:, 1] = np.arange(30)
res_1 = "Успех"

# 2. Присваивание (30,) в (30, 1) -> падает
try:
    m[:, 1:2] = np.arange(30)
    res_2 = "Успех"
except ValueError as e:
    res_2 = f"ValueError: {e}"

# 3. Присваивание (30, 1) в (30, 1) -> работает
m[:, 1:2] = np.arange(30)[:, None]
res_3 = "Успех"

print("1) m[:, 1] = arange(30)           ->", res_1)
print("2) m[:, 1:2] = arange(30)         ->", res_2)
print("3) m[:, 1:2] = arange(30)[:, None]->", res_3)

assert shape_1d == (30,) and shape_2d == (30, 1)
assert "ValueError" in res_2 and res_3 == "Успех"
print("OK: все проверки пройдены!")
