import json
import numpy as np
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"

raw_data = {
    "before": [10, 10, 10, 20, 20],
    "after": [10, 10, 18, 20, 20]
}
data_file.write_text(json.dumps(raw_data, indent=2), encoding="utf-8")

loaded = json.loads(data_file.read_text(encoding="utf-8"))
before = np.array(loaded["before"])
after = np.array(loaded["after"])

diff_mean = abs(np.mean(after) - np.mean(before))
diff_med = abs(np.median(after) - np.median(before))

print(f"До:    mean={np.mean(before)}, median={np.median(before)}")
print(f"После: mean={np.mean(after)}, median={np.median(after)}")
print(f"Изменение среднего: {diff_mean:.2f}")
print(f"Изменение медианы:  {diff_med:.2f}")

assert np.sum(before != after) == 1
assert diff_med > diff_mean
print("OK: все проверки пройдены!")
