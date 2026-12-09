import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.csv"
plot_file = base_dir / "histograms.png"

rng = np.random.default_rng(123)

# 1. Нормальная выборка (n = 100), приводим точно к mean = 0, std = 1
raw_norm = rng.normal(0, 1, 100)
norm_sample = (raw_norm - np.mean(raw_norm)) / np.std(raw_norm, ddof=1)

# 2. Двугорбая симметричная выборка (50 точек около -1 и 50 точек около +1), приводим к mean = 0, std = 1
raw_bi = np.concatenate([rng.normal(-1.0, 0.25, 50), rng.normal(1.0, 0.25, 50)])
bimodal_sample = (raw_bi - np.mean(raw_bi)) / np.std(raw_bi, ddof=1)

df = pd.DataFrame({"normal": norm_sample, "bimodal": bimodal_sample})
df.to_csv(data_file, index=False)

# Загружаем и проверяем
loaded = pd.read_csv(data_file)
s_norm = loaded["normal"].to_numpy()
s_bi = loaded["bimodal"].to_numpy()

p_norm = stats.shapiro(s_norm).pvalue
p_bi = stats.shapiro(s_bi).pvalue

print(f"Нормальная: mean={np.mean(s_norm):.4f}, sd={np.std(s_norm, ddof=1):.4f}, Shapiro p={p_norm:.4f}")
print(f"Двугорбая:  mean={np.mean(s_bi):.4f}, sd={np.std(s_bi, ddof=1):.4f}, Shapiro p={p_bi:.4e}")

assert abs(np.mean(s_norm) - np.mean(s_bi)) < 0.01
assert abs(np.std(s_norm, ddof=1) - np.std(s_bi, ddof=1)) < 0.01
assert p_norm > 0.05 and p_bi < 0.001

# Строим две гистограммы рядом
fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
axes[0].hist(s_norm, bins=12, color="steelblue", edgecolor="black", alpha=0.8)
axes[0].set_title(f"Нормальная (mean=0, sd=1)\nShapiro p = {p_norm:.3f}")
axes[0].set_xlabel("Значение")
axes[0].set_ylabel("Частота")

axes[1].hist(s_bi, bins=12, color="coral", edgecolor="black", alpha=0.8)
axes[1].set_title(f"Двугорбая (mean=0, sd=1)\nShapiro p = {p_bi:.2e}")
axes[1].set_xlabel("Значение")

plt.tight_layout()
plt.savefig(plot_file, dpi=150)
plt.close()

print(f"График сохранён: {plot_file.name}")
print("OK: все проверки пройдены!")
