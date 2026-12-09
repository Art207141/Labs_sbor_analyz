import numpy as np
from pathlib import Path

base_dir = Path(__file__).parent
table_file = base_dir / "results.csv"

rows = ["n,np_sum,add_reduce_int32,exact_python"]
min_n = None

for n in range(65534, 65540):
    arr = np.arange(n, dtype=np.int32)
    s_np = int(np.sum(arr))
    s_red = int(np.add.reduce(arr, dtype=np.int32))  # <--- ИСПРАВЛЕНО: явно передали dtype=np.int32
    s_exact = n * (n - 1) // 2
    rows.append(f"{n},{s_np},{s_red},{s_exact}")
    if s_np != s_red and min_n is None:
        min_n = n

table_file.write_text("\n".join(rows), encoding="utf-8")
print("\n".join(rows))
print(f"\nМинимальное n расхождения: {min_n}")

assert min_n == 65537, "Ожидалось n = 65537"
assert int(np.sum(np.arange(min_n, dtype=np.int32))) == min_n * (min_n - 1) // 2
assert int(np.add.reduce(np.arange(min_n, dtype=np.int32), dtype=np.int32)) < 0  # <--- ИСПРАВЛЕНО: и здесь тоже
print("OK: все проверки пройдены!")