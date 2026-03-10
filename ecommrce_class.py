class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total_price(self):
        return self.price * self.quantity

    def update_quantity(self, amount):
        self.quantity += amount


class DiscountedProduct(Product):
    def __init__(self, name, price, quantity, discount_percentage):
        super().__init__(name, price, quantity)
        self.discount_percentage = discount_percentage

    def get_total_price(self):
        total_price = super().get_total_price()
        discount_amount = total_price * (self.discount_percentage / 100)
        return total_price - discount_amount


class Cart:
    def __init__(self):
        self.products = {}

    def add_product(self, product, quantity):
        if product.name in self.products:
            self.products[product.name].update_quantity(quantity)
        else:
            product.update_quantity(quantity)
            self.products[product.name] = product

    def remove_product(self, product_name):
        if product_name in self.products:
            del self.products[product_name]
        else:
            print("Product not found in the cart.")

    def get_cart_total(self):
        total = sum(product.get_total_price() for product in self.products.values())
        return total

    def list_products(self):
        if not self.products:
            print("Cart is empty.")
        else:
            for product in self.products.values():
                print(f"{product.name}: {product.quantity} @ ${product.price:.2f} each, Total: ${product.get_total_price():.2f}")


# Example usage
if __name__ == "__main__":
    cart = Cart()
    
    product1 = Product("Laptop", 1000, 1)
    product2 = DiscountedProduct("Smartphone", 500, 2, 10)  # 10% discount
    
    cart.add_product(product1, 1)
    cart.add_product(product2, 2)
    
    cart.list_products()  # List all products in the cart
    print(f"Total cart price: ${cart.get_cart_total():.2f}")  # Display total price
