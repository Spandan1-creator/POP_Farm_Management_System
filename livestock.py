# LIVESTOK CLASS
class Livestock:
    def __init__(self, animal_type, quantity):
        self.animal_type = animal_type
        self.quantity = quantity

    def display_info(self):
        print(f"Livestock Type: {self.animal_type}")
        print(f"Quantity: {self.quantity}")
