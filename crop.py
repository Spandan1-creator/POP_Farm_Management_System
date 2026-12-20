# CROP CLASS
class Crop:
    def __init__(self, name, category, area):
        self.name = name
        self.category = category
        self.area = area

    def display_info(self):
        print(f"Crop Name: {self.name}")
        print(f"Category: {self.category}")
        print(f"Area: {self.area} acres")