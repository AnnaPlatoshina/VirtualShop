from product import Product, ProductCatalog
from cart import ShoppingCart
from utils import initialize_catalog, display_sorting_options, display_sorting_criteria, get_sorting_algorithm, \
    get_sorting_criteria


def main():
    catalog = initialize_catalog()
    cart = ShoppingCart()

    print("Добро пожаловать в виртуальный магазин!")

    while True:
        print("\nГлавное меню:")
        print("1. Просмотреть каталог товаров")
        print("2. Добавить товар в корзину")
        print("3. Удалить товар из корзины")
        print("4. Просмотреть корзину")
        print("5. Сортировать товары в корзине")
        print("6. Очистить корзину")
        print("7. Выход")

        choice = input("Выберите действие (1-7): ")

        if choice == '1':
            catalog.display_catalog()

        elif choice == '2':
            catalog.display_catalog()
            product_name = input("Введите название товара для добавления в корзину: ")
            product = catalog.get_product_by_name(product_name)
            if product:
                try:
                    quantity = int(input("Введите количество: "))
                    print(cart.add_item(product, quantity))
                except ValueError:
                    print("Пожалуйста, введите корректное количество.")
            else:
                print(f"Товар с названием '{product_name}' не найден.")

        elif choice == '3':
            if not cart.items:
                print("Ваша корзина пуста.")
                continue

            cart.display_cart()
            product_name = input("Введите название товара для удаления из корзины: ")
            try:
                quantity = int(input("Введите количество для удаления: "))
                print(cart.remove_item(product_name, quantity))
            except ValueError:
                print("Пожалуйста, введите корректное количество.")

        elif choice == '4':
            cart.display_cart()

        elif choice == '5':
            if not cart.items:
                print("Ваша корзина пуста. Нет товаров для сортировки.")
                continue

            display_sorting_options()
            algo_choice = input("Выберите алгоритм сортировки (1-5): ")

            display_sorting_criteria()
            criteria_choice = input("Выберите критерий сортировки (1-3): ")

            order_choice = input("Сортировать по возрастанию (1) или убыванию (2)? ")

            try:
                algo_choice = int(algo_choice)
                criteria_choice = int(criteria_choice)
                reverse = order_choice == '2'

                if algo_choice == 5:  # Встроенная сортировка Python
                    criteria = get_sorting_criteria(criteria_choice)
                    if criteria:
                        cart.apply_sorting(criteria, reverse)
                        print("Корзина отсортирована с помощью встроенной сортировки Python.")
                    else:
                        print("Неверный выбор критерия сортировки.")
                else:
                    algorithm = get_sorting_algorithm(algo_choice)
                    criteria = get_sorting_criteria(criteria_choice)

                    if algorithm and criteria:
                        key_func = {
                            'price': lambda x: x.price,
                            'weight': lambda x: x.weight,
                            'category': lambda x: x.category
                        }[criteria]

                        cart.items = algorithm(cart.items, key_func, reverse)
                        print(f"Корзина отсортирована с помощью {algorithm.__name__}.")
                    else:
                        print("Неверный выбор алгоритма или критерия сортировки.")

            except ValueError:
                print("Пожалуйста, введите корректные числовые значения.")

        elif choice == '6':
            print(cart.clear_cart())

        elif choice == '7':
            print("Спасибо за посещение нашего магазина!")
            break

        else:
            print("Неверный ввод. Пожалуйста, выберите действие от 1 до 7.")


if __name__ == "__main__":
    main()