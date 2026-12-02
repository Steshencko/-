def create_product(name, quantity=0):
    """Вход: название товара, начальное количество.
    Выход: словарь-запись товара."""
    return {"name": name, "quantity": quantity}


def receive_stock(product, amount):
    """Приход товара: увеличивает quantity на amount.
    Вход: словарь товара, количество прихода (amount >= 0).
    Выход: None (изменяет словарь)."""
    if amount < 0:
        raise ValueError("Количество прихода не может быть отрицательным")
    product["quantity"] += amount


def ship_stock(product, amount):
    """Отгрузка товара: уменьшает quantity на amount.
    Вход: словарь товара, количество отгрузки.
    Выход: None (изменяет словарь).
    Исключение ValueError, если amount > quantity."""
    if amount > product["quantity"]:
        raise ValueError("Недостаточно товара на складе")
    product["quantity"] -= amount


def get_quantity(product):
    """Вход: словарь товара.
    Выход: текущее количество товара на складе."""
    return product["quantity"]


# Демонстрация
if __name__ == "__main__":
    p = create_product("Гвозди", 100)
    receive_stock(p, 50)
    ship_stock(p, 30)
    print("Количество после операций:", get_quantity(p))  # 120

    # Нарушение инкапсуляции: прямое изменение в обход функций
    p["quantity"] = 999999
    print("После прямого изменения:  ", get_quantity(p))  # 999999
    # Интерпретатор не выдал ни ошибки, ни предупреждения —
    # инкапсуляция здесь держится только на соглашении.
