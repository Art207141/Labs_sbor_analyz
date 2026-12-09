import json
import numpy as np
from pathlib import Path

base_dir = Path(__file__).parent
data_file = base_dir / "data.json"

# Запрос строго по 1-й теме; короткий документ точно по теме; длинный — с большим шумом по 2-й теме
vectors = {
    "query": [1.0, 0.0],
    "doc_short_rel": [2.0, 0.0],
    "doc_long_irrel": [3.0, 10.0]
}
data_file.write_text(json.dumps(vectors), encoding="utf-8")

loaded = json.loads(data_file.read_text(encoding="utf-8"))
q = np.array(loaded["query"])
d_short = np.array(loaded["doc_short_rel"])
d_long = np.array(loaded["doc_long_irrel"])

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

dot_short = float(np.dot(q, d_short))
dot_long = float(np.dot(q, d_long))

cos_short = cosine(q, d_short)
cos_long = cosine(q, d_long)

print(f"Dot product -> Короткий релевантный: {dot_short:.4f} | Длинный нерелевантный: {dot_long:.4f}")
print(f"Cosine sim  -> Короткий релевантный: {cos_short:.4f} | Длинный нерелевантный: {cos_long:.4f}")

assert dot_long > dot_short, "Dot product должен поставить выше длинный документ"
assert cos_short > cos_long, "Cosine similarity должен поставить выше короткий релевантный документ"
print("OK: все проверки пройдены!")
