# ОБЩИЕ ТЕСТОВЫЕ ДАННЫЕ
STUDENTS = [("Анна", 4.2), ("Борис", 3.8), ("Вера", 4.9), ("Глеб", 4.0)]
EXPECTED = [("Вера", 4.9), ("Анна", 4.2), ("Глеб", 4.0), ("Борис", 3.8)]

# РЕАЛИЗАЦИЯ 1 — ПРОЦЕДУРНАЯ ПАРАДИГМА
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


def merge_sort(students):
    if len(students) <= 1:
        return students
    mid = len(students) // 2
    left = merge_sort(students[:mid])
    right = merge_sort(students[mid:])
    return merge(left, right)

# РЕАЛИЗАЦИЯ 2 — ФУНКЦИОНАЛЬНАЯ ПАРАДИГМА
def merge_fp(left, right):
    if not left:
        return right
    if not right:
        return left
    if left[0][1] >= right[0][1]:
        return [left[0]] + merge_fp(left[1:], right)
    else:
        return [right[0]] + merge_fp(left, right[1:])


def merge_sort_fp(students):
    if len(students) <= 1:
        return students
    mid = len(students) // 2
    return merge_fp(merge_sort_fp(students[:mid]),
                    merge_sort_fp(students[mid:]))

# ДЕМОНСТРАЦИЯ И СРАВНЕНИЕ
def main():
    print("=" * 60)
    print("ЛР № 12. Вариант 1 (И1): merge sort студентов по баллу")
    print("Парадигмы: процедурная + функциональная")
    print("=" * 60)
    print("Входные данные:", STUDENTS)
    print("Ожидаемый результат:", EXPECTED)
    print("=" * 60)

    proc_result = merge_sort(STUDENTS)
    print("\n[1] Процедурная реализация (индексы, накопитель, while):")
    print("    ", proc_result)

    fp_result = merge_sort_fp(STUDENTS)
    print("\n[2] Функциональная реализация (рекурсия, без циклов):")
    print("    ", fp_result)

    print("\n" + "-" * 60)
    print("Сравнение результатов:")
    print("    Процедурная  == Функциональная:", proc_result == fp_result)
    print("    Обе == ожидаемый результат:      ",
          proc_result == fp_result == EXPECTED)
    assert proc_result == fp_result == EXPECTED, "Результаты различаются!"
    print("    Проверка assert пройдена: результаты идентичны.")
    print("-" * 60)


if __name__ == "__main__":
    main()
