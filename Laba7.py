import sys, time

# Задание 1 — обычная рекурсия
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)   # умножение после возврата — не хвостовой вызов

# Задание 2 — хвостовая рекурсия с аккумулятором
def factorial_tail(n, acc=1):
    if n == 0:
        return acc
    return factorial_tail(n - 1, acc * n)   # последняя операция — рекурсивный вызов

# Совпадение результатов
for n in [0, 1, 5, 10, 20]:
    assert factorial(n) == factorial_tail(n)
print("Результаты совпадают:", [factorial(n) for n in (0, 5, 10)])

# Максимальная глубина
sys.setrecursionlimit(100000)

def max_depth(f):
    lo, hi, err = 1, 20000, None
    while lo <= hi:
        mid = (lo + hi) // 2
        try:
            f(mid); lo = mid + 1
        except RecursionError:
            err = mid; hi = mid - 1
    return err - 1 if err else 20000

print("max n обычная:  ", max_depth(factorial))
print("max n хвостовая:", max_depth(factorial_tail))

# Время
sys.setrecursionlimit(5000)
n = 900
t0 = time.perf_counter(); factorial(n);      t1 = time.perf_counter()
factorial_tail(n);                            t2 = time.perf_counter()
print(f"обычная:   {t1 - t0:.6f} с")
print(f"хвостовая: {t2 - t1:.6f} с")
