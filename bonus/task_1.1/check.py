import json
import numpy as np
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"

# Сохраняем в обычный читаемый JSON
raw_data = {
    "a":[0, 0, 0, 0, 0, 0, 0, 0, 6, 6, 6, 6, 6, 6, 6],
    "b": [-4, -4, 2, 2, 2, 2, 2, 5, 5, 5, 5, 5, 5, 5, 5]
}
data_file.write_text(json.dumps(raw_data, indent=2), encoding="utf-8")

# Загружаем и проверяем
loaded = json.loads(data_file.read_text(encoding="utf-8"))
a = np.array(loaded["a"])
b = np.array(loaded["b"])

mean_a, mean_b = np.mean(a), np.mean(b)
std_a, std_b = np.std(a, ddof=1), np.std(b, ddof=1)
med_a, med_b = np.median(a), np.median(b)

print(f"Выборка A: mean={mean_a:.10f}, std={std_a:.10f}, median={med_a}")
print(f"Выборка B: mean={mean_b:.10f}, std={std_b:.10f}, median={med_b}")
print(f"Разница медиан: {abs(med_a - med_b)}")

assert len(a) == 15 and len(b) == 15
assert round(mean_a, 9) == round(mean_b, 9)
assert round(std_a, 9) == round(std_b, 9)
assert abs(med_a - med_b) >= 5
print("OK: все проверки пройдены!")