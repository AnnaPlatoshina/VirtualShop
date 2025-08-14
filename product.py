class Product:
    def __init__(self, name, category, price, weight, description=""):
        self.name = name
        self.category = category
        self.price = price
        self.weight = weight
        self.description = description

    def __str__(self):
        return f"{self.name} ({self.category}): ${self.price}, {self.weight}g"

    def __repr__(self):
        return self.__str__()


class ProductCatalog:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        return f"Товар {product.name} добавлен в каталог."

    def remove_product(self, product_name):
        for product in self.products:
            if product.name == product_name:
                self.products.remove(product)
                return f"Товар {product_name} удален из каталога."
        return f"Товар {product_name} не найден в каталоге."

    def edit_product(self, product_name, **kwargs):
        for product in self.products:
            if product.name == product_name:
                for key, value in kwargs.items():
                    if hasattr(product, key):
                        setattr(product, key, value)
                return f"Товар {product_name} изменен."
        return f"Товар {product_name} не найден в каталоге."

    def display_catalog(self):
        if not self.products:
            print("Каталог товаров пуст.")
            return
        print("Каталог товаров:")
        for idx, product in enumerate(self.products, 1):
            print(f"{idx}. {product}")

    def get_product_by_name(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None