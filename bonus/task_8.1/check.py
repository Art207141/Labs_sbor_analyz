import json
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"
plot_file = base_dir / "boxplots.png"

raw_data = {
    "a": [0, 2, 2, 2, 2, 2, 10, 10, 10, 10],
    "b": [0, 0, 0, 0, 8, 8, 8, 8, 8, 10]
}
data_file.write_text(json.dumps(raw_data), encoding="utf-8")

loaded = json.loads(data_file.read_text(encoding="utf-8"))
a = np.array(loaded["a"])
b = np.array(loaded["b"])

mean_a, mean_b = float(np.mean(a)), float(np.mean(b))
range_a, range_b = int(np.ptp(a)), int(np.ptp(b))
med_a, med_b = float(np.median(a)), float(np.median(b))
diff_med = abs(med_a - med_b)

print(f"Выборка A: mean={mean_a}, range={range_a}, median={med_a}")
print(f"Выборка B: mean={mean_b}, range={range_b}, median={med_b}")
print(f"Разница медиан: {diff_med}")

assert len(a) == 10 and len(b) == 10
assert mean_a == mean_b == 5.0
assert range_a == range_b == 10
assert diff_med >= 4.0

# Строим и сохраняем два боксплота
plt.figure(figsize=(7, 4))
plt.boxplot([a, b], tick_labels=["Выборка A (медиана 2.0)", "Выборка B (медиана 8.0)"])
plt.title("Одинаковые среднее (5.0) и размах (10), разные ящики")
plt.ylabel("Значения")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(plot_file, dpi=150)
plt.close()

print(f"График сохранён: {plot_file.name}")
print("OK: все проверки пройдены!")
