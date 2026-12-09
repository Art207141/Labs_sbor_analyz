# Бонусные задания по курсу «Сбор и анализ данных»

В этом разделе собраны решения **14 бонусных задач** по статистике, NumPy, Pandas, визуализации и метрикам расстояний. 

Каждая папка содержит:
- **Исходные данные** (`.json` или `.csv`)
- **Скрипт автоматической проверки** (`check.py`), который воспроизводит данные, печатает сводку и проверяет выполнение всех условий через `assert`
- **Отчёт с выводами** (`README.md`) и графики (`.png`), где они требуются по условию

## Список выполненных заданий

| № | Блок | Задача | Отчёт | Проверка |
| :---: | :--- | :--- | :---: | :---: |
| **1.1** | Описательная статистика | Две выборки, которые не отличить по сводке | [README.md](./task_1.1/README.md) | [check.py](./task_1.1/check.py) |
| **1.2** | Описательная статистика | Медиана не всегда спасает | [README.md](./task_1.2/README.md) | [check.py](./task_1.2/check.py) |
| **3.1** | NumPy: типы и арифметика | Тихая трансляция | [README.md](./task_3.1/README.md) | [check.py](./task_3.1/check.py) |
| **3.2** | NumPy: типы и арифметика | `np.sum` и `np.add.reduce` — это одно и то же? | [README.md](./task_3.2/README.md) | [check.py](./task_3.2/check.py) |
| **4.2** | NumPy 2D | Столбец и столбец в скобках | [README.md](./task_4.2/README.md) | [check.py](./task_4.2/check.py) |
| **6.2** | Pandas: загрузка и типы | `merge` и размножение строк | [README.md](./task_6.2/README.md) | [check.py](./task_6.2/check.py) |
| **6.3** | Pandas: загрузка и типы | Порядок операций решает | [README.md](./task_6.3/README.md) | [check.py](./task_6.3/check.py) |
| **7.2** | Pandas: прикладные задачи | Скидка и рейтинг категорий | [README.md](./task_7.2/README.md) | [check.py](./task_7.2/check.py) |
| **8.1** | Визуализация | Одинаковые сводки, разные ящики | [README.md](./task_8.1/README.md) | [check.py](./task_8.1/check.py) |
| **10.1** | T-тесты и поправки | Холм против Бонферрони | [README.md](./task_10.1/README.md) | [check.py](./task_10.1/check.py) |
| **10.2** | T-тесты и поправки | `p` маленькое, эффект никакой | [README.md](./task_10.2/README.md) | [check.py](./task_10.2/check.py) |
| **11.2** | Проверка на нормальность | Одинаковые среднее и sd | [README.md](./task_11.2/README.md) | [check.py](./task_11.2/check.py) |
| **12.2** | Препроцессинг | Масштабирование и соседи | [README.md](./task_12.2/README.md) | [check.py](./task_12.2/check.py) |
| **14.2** | Эмбеддинги и расстояния | Dot и косинус | [README.md](./task_14.2/README.md) | [check.py](./task_14.2/check.py) |

## Зависимости и запуск

Для запуска всех скриптов проверки требуются библиотеки `numpy`, `pandas`, `matplotlib`, `scipy` и `statsmodels`:

```bash
pip install numpy pandas matplotlib scipy statsmodels
```

Запуск проверки любой задачи (на примере задачи `1.1`):

```bash
python bonus/task_1.1/check.py
```
