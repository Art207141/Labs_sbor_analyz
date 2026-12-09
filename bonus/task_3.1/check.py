import json
import numpy as np
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"

raw_data = {
    "a": [1, 2, 2, 3, 3, 3],
    "b": [[1], [2], [2], [3], [3], [3]]
}
data_file.write_text(json.dumps(raw_data), encoding="utf-8")

loaded = json.loads(data_file.read_text(encoding="utf-8"))
a = np.array(loaded["a"])
b = np.array(loaded["b"])

diff = a - b
zeros_count = int(np.sum(diff == 0))
expected_zeros = 1*1 + 2*2 + 3*3

print("Матрица a - b:\n", diff)
print(f"Число нулей: {zeros_count} (теоретически: {expected_zeros})")

assert diff.shape == (6, 6), "Ожидалась матрица 6x6"
assert zeros_count == expected_zeros, "Число нулей не совпадает с суммой произведений кратностей"

try:
    assert a.shape == b.shape, f"Несовпадение форм: {a.shape} != {b.shape}"
except AssertionError as err:
    print("Перехвачена ошибка формы:", err)

print("OK: все проверки пройдены!")