import json
import numpy as np
from pathlib import Path
from statsmodels.stats.multitest import multipletests

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"

pvals = [0.001, 0.0052, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
data_file.write_text(json.dumps({"p_values": pvals}), encoding="utf-8")

loaded = json.loads(data_file.read_text(encoding="utf-8"))
p = np.array(loaded["p_values"])

rej_bonf, p_bonf, _, _ = multipletests(p, alpha=0.05, method="bonferroni")
rej_holm, p_holm, _, _ = multipletests(p, alpha=0.05, method="holm")

print("i | raw_p  | bonf_p | reject_bonf | holm_p | reject_holm")
print("-" * 58)
for i in range(len(p)):
    print(f"{i+1:2d}| {p[i]:6.4f} | {p_bonf[i]:6.4f} | {str(rej_bonf[i]):11s} | {p_holm[i]:6.4f} | {str(rej_holm[i])}")

print(f"\nОтвергнуто Бонферрони: {int(np.sum(rej_bonf))}")
print(f"Отвергнуто Холмом:      {int(np.sum(rej_holm))}")

assert len(p) == 10
assert int(np.sum(rej_bonf)) == 1, "Бонферрони должен отвергнуть ровно 1 гипотезу"
assert int(np.sum(rej_holm)) == 2, "Холм должен отвергнуть ровно 2 гипотезы"
print("OK: все проверки пройдены!")
