#SALE CLASS
class Sale:

    def __init__(self, product, quantity, price):
        self.product = product
        self.quantity = quantity
        self.price = price
        self.total = quantity * price

    def display_info(self):
        print("Product:", self.product)
        print("Quantity:", self.quantity)
        print("Price per unit: Rs.", self.price)
        print("Total: Rs.", self.total)

