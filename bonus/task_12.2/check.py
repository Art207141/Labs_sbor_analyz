import json
import numpy as np
from scipy.spatial.distance import pdist, squareform
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"

# Точка A (запрос), B (близка по X, далека по Y), C (далека по X, близка по Y)
points = [
    [0.0, 0.0],    # A
    [10.0, 5.0],   # B
    [20.0, 0.1]    # C
]
data_file.write_text(json.dumps({"points": points}), encoding="utf-8")

loaded = json.loads(data_file.read_text(encoding="utf-8"))
pts = np.array(loaded["points"], dtype=float)

# 1. Расстояния ДО масштабирования
dist_before = squareform(pdist(pts))
# Ближайший сосед для точки 0 (A) среди остальных (индексы 1 и 2)
nn_before = int(np.argmin(dist_before[0, 1:]) + 1)

# 2. Делим каждый столбец на его стандартное отклонение (sd)
stds = pts.std(axis=0, ddof=1)
pts_scaled = pts / stds
dist_after = squareform(pdist(pts_scaled))
nn_after = int(np.argmin(dist_after[0, 1:]) + 1)

names = ["A", "B", "C"]
print("Матрица расстояний ДО:\n", np.round(dist_before, 4))
print(f"Ближайший сосед к A ДО:    {names[nn_before]} (расстояние = {dist_before[0, nn_before]:.4f})")

print("\nМатрица расстояний ПОСЛЕ (деление на sd):\n", np.round(dist_after, 4))
print(f"Ближайший сосед к A ПОСЛЕ: {names[nn_after]} (расстояние = {dist_after[0, nn_after]:.4f})")

assert nn_before == 1 and nn_after == 2, "Ближайший сосед должен измениться с B на C"
print("OK: все проверки пройдены!")
