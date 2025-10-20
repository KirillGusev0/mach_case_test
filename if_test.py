import random
import timeit
import matplotlib.pyplot as plt
from dataclasses import dataclass

# --- Тестовые данные ---
ordered = list(range(1, 11))
reversed_order = list(range(10, 0, -1))
random_fixed = [3, 10, 1, 7, 5, 9, 2, 6, 8, 4]
partial = [1, 3, 7]

# --- сценарии адаптации и сбросов ---
repeat_first = [1] * 100
repeat_last = [10] * 100
mixed_reset = ([1] * 4 + [10]) * 20          # базовый сброс
mixed_reset_near = ([1] * 4 + [2]) * 20      # сброс на ближнюю ветку
repeat_last_reset = ([10, 10, 10, 9]) * 25   # сброс на предпоследнюю ветку

structured_data = [
    ("point", (1, 2)),
    ("circle", (0, 0, 5)),
    ("rect", (0, 0, 10, 20)),
]

@dataclass
class Point:
    x: float
    y: float

@dataclass
class Circle:
    x: float
    y: float
    r: float

@dataclass
class Rect:
    x: float
    y: float
    w: float
    h: float

dataclass_data = [
    Point(1, 2),
    Circle(0, 0, 5),
    Rect(0, 0, 10, 20),
]

# --- полный набор тестовых данных ---
datasets = {
    "ordered": ordered,
    "reversed": reversed_order,
    "random_fixed": random_fixed,
    "partial": partial,
    "repeat_first": repeat_first,
    "repeat_last": repeat_last,
    "mixed_reset": mixed_reset,
    "mixed_reset_near": mixed_reset_near,
    "repeat_last_reset": repeat_last_reset,
    "structured_data": structured_data,
    "dataclass_data": dataclass_data,
}

# --- тестируемые функции ---
def match_case(x):
    match x:
        case 1: return 1
        case 2: return 2
        case 3: return 3
        case 4: return 4
        case 5: return 5
        case 6: return 6
        case 7: return 7
        case 8: return 8
        case 9: return 9
        case 10: return 10
        case _: return 0

def if_elif_else(x):
    if x == 1: return 1
    elif x == 2: return 2
    elif x == 3: return 3
    elif x == 4: return 4
    elif x == 5: return 5
    elif x == 6: return 6
    elif x == 7: return 7
    elif x == 8: return 8
    elif x == 9: return 9
    elif x == 10: return 10
    else: return 0

def multiple_if(x):
    if x == 1: return 1
    if x == 2: return 2
    if x == 3: return 3
    if x == 4: return 4
    if x == 5: return 5
    if x == 6: return 6
    if x == 7: return 7
    if x == 8: return 8
    if x == 9: return 9
    if x == 10: return 10
    return 0

# --- функция измерения ---
def benchmark(func, dataset, repeat=5, number=100_000):
    setup_code = f"from __main__ import {func.__name__}, dataset"
    stmt = f"for x in dataset: {func.__name__}(x)"
    times = timeit.repeat(stmt=stmt, setup=setup_code, repeat=repeat, number=number)
    return min(times) / number

# --- запуск тестов ---
results = {}
for name, dataset in datasets.items():
    res_match = benchmark(match_case, dataset)
    res_elif = benchmark(if_elif_else, dataset)
    res_if = benchmark(multiple_if, dataset)
    results[name] = {
        "match/case": res_match,
        "if/elif/else": res_elif,
        "if/if/if": res_if
    }

# --- таблица результатов ---
print(f"{'Dataset':<20} {'match/case':<15} {'if/elif/else':<15} {'if/if/if':<15}")
print("-" * 70)
for name, res in results.items():
    print(f"{name:<20} {res['match/case']:<15.10f} {res['if/elif/else']:<15.10f} {res['if/if/if']:<15.10f}")

# --- анализ разницы ---
print("\n=== Сравнение производительности (абсолютно и в %) ===")
for name, res in results.items():
    match_time = res["match/case"]
    elif_time = res["if/elif/else"]
    if_time = res["if/if/if"]

    abs_vs_elif = match_time - elif_time
    abs_vs_if = match_time - if_time
    rel_vs_elif = (abs_vs_elif / elif_time) * 100
    rel_vs_if = (abs_vs_if / if_time) * 100

    faster_slower_elif = "медленнее" if rel_vs_elif > 0 else "быстрее"
    faster_slower_if = "медленнее" if rel_vs_if > 0 else "быстрее"

    print(f"\n[{name}]")
    print(f"  vs if/elif/else: {abs_vs_elif:+.10f} сек ({abs(rel_vs_elif):.2f}% {faster_slower_elif})")
    print(f"  vs if/if/if:     {abs_vs_if:+.10f} сек ({abs(rel_vs_if):.2f}% {faster_slower_if})")

# --- график ---
labels = list(results.keys())
x = range(len(labels))
match_times = [results[k]["match/case"] for k in labels]
elif_times = [results[k]["if/elif/else"] for k in labels]
if_times = [results[k]["if/if/if"] for k in labels]

width = 0.25
plt.figure(figsize=(13, 6))
plt.bar([i - width for i in x], match_times, width=width, label="match/case")
plt.bar(x, elif_times, width=width, label="if/elif/else")
plt.bar([i + width for i in x], if_times, width=width, label="if/if/if")
plt.xticks(x, labels, rotation=15)
plt.ylabel("Среднее время на итерацию (сек)")
plt.title("Сравнение скорости конструкций ветвления в Python (включая адаптацию и сбросы)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()
