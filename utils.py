def initialize_catalog():
    from product import Product, ProductCatalog

    catalog = ProductCatalog()

    # Добавляем тестовые товары
    products = [
        Product("Ноутбук", "Электроника", 999.99, 1500, "Мощный ноутбук для работы и игр"),
        Product("Смартфон", "Электроника", 699.99, 200, "Последняя модель смартфона"),
        Product("Кофеварка", "Бытовая техника", 49.99, 1200, "Автоматическая кофеварка"),
        Product("Футболка", "Одежда", 19.99, 150, "Хлопковая футболка"),
        Product("Книга", "Книги", 14.99, 300, "Интересная книга"),
        Product("Наушники", "Электроника", 99.99, 250, "Беспроводные наушники"),
        Product("Чайник", "Бытовая техника", 29.99, 800, "Электрический чайник"),
        Product("Джинсы", "Одежда", 39.99, 400, "Классические джинсы"),
        Product("Кружка", "Посуда", 7.99, 200, "Керамическая кружка"),
        Product("Мышь", "Электроника", 24.99, 100, "Компьютерная мышь")
    ]

    for product in products:
        catalog.add_product(product)

    return catalog


def display_sorting_options():
    print("\nДоступные алгоритмы сортировки:")
    print("1. Пузырьковая сортировка (Bubble Sort)")
    print("2. Сортировка вставками (Insertion Sort)")
    print("3. Быстрая сортировка (Quick Sort)")
    print("4. Сортировка слиянием (Merge Sort)")
    print("5. Встроенная сортировка Python")


def display_sorting_criteria():
    print("\nКритерии сортировки:")
    print("1. По цене")
    print("2. По весу")
    print("3. По категории")


def get_sorting_algorithm(choice):
    from sorting_algorithms import bubble_sort, insertion_sort, quick_sort, merge_sort

    algorithms = {
        1: bubble_sort,
        2: insertion_sort,
        3: quick_sort,
        4: merge_sort,
        5: None  # Встроенная сортировка Python
    }

    return algorithms.get(choice, None)


def get_sorting_criteria(choice):
    criteria = {
        1: 'price',
        2: 'weight',
        3: 'category'
    }

    return criteria.get(choice, None)