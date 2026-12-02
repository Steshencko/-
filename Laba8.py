raw_scores = [78.456, None, 91.203, None, 55.789, 88.001, 64.5, None, 72.999]

# Задание 1
clean_scores = list(
    map(lambda s: round(s),
        filter(lambda s: s is not None, raw_scores))
)
print("Задание 1 (map/filter):        ", clean_scores)

# Задание 2
clean_scores_lc = [round(s) for s in raw_scores if s is not None]
print("Задание 2 (list comprehension):", clean_scores_lc)

# Проверка совпадения
assert clean_scores_lc == clean_scores
print("Результаты идентичны:", clean_scores)
