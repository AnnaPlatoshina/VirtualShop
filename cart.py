from product import Product


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product, quantity=1):
        for item in self.items:
            if item['product'].name == product.name:
                item['quantity'] += quantity
                return f"Количество товара {product.name} увеличено на {quantity}."

        self.items.append({'product': product, 'quantity': quantity})
        return f"Товар {product.name} добавлен в корзину."

    def remove_item(self, product_name, quantity=1):
        for item in self.items:
            if item['product'].name == product_name:
                if item['quantity'] <= quantity:
                    self.items.remove(item)
                    return f"Товар {product_name} полностью удален из корзины."
                else:
                    item['quantity'] -= quantity
                    return f"Количество товара {product_name} уменьшено на {quantity}."
        return f"Товар {product_name} не найден в корзине."

    def display_cart(self):
        if not self.items:
            print("Ваша корзина пуста.")
            return

        print("Содержимое корзины:")
        total = 0.0
        for idx, item in enumerate(self.items, 1):
            product = item['product']
            subtotal = product.price * item['quantity']
            total += subtotal
            print(f"{idx}. {product.name} - {item['quantity']} x ${product.price} = ${subtotal:.2f}")

        print(f"\nОбщая стоимость: ${total:.2f}")

    def get_total_price(self):
        return sum(item['product'].price * item['quantity'] for item in self.items)

    def clear_cart(self):
        self.items = []
        return "Корзина очищена."

    def get_items_sorted(self, key_func, reverse=False):
        """Возвращает отсортированный список товаров"""
        return sorted(self.items, key=lambda x: key_func(x['product']), reverse=reverse)

    def apply_sorting(self, sort_key, reverse=False):
        """Применяет сортировку к корзине"""
        if sort_key == 'price':
            self.items = self.get_items_sorted(lambda x: x.price, reverse)
        elif sort_key == 'weight':
            self.items = self.get_items_sorted(lambda x: x.weight, reverse)
        elif sort_key == 'category':
            self.items = self.get_items_sorted(lambda x: x.category, reverse)
        else:
            raise ValueError("Неподдерживаемый ключ сортировки")