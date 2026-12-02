from functools import reduce

raw_scores = [78.456, None, 91.203, None, 55.789, 88.001, None, 100.0]

# Задание 1: map + filter
clean_scores = list(
    map(lambda s: round(s),
        filter(lambda s: s is not None, raw_scores))
)
print("Задание 1:", clean_scores)

# Задание 2: list comprehension
clean_scores_lc = [round(s) for s in raw_scores if s is not None]
print("Задание 2:", clean_scores_lc)

assert clean_scores_lc == clean_scores
print("Результаты совпадают")

# Комментарий ML: очистка целевой переменной (удаление пропусков и округление оценок)
# — типовой шаг предобработки перед обучением модели успеваемости.
