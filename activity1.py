class Clothes:
    def __init__(self, cloth_type, size, color, price):
        self.cloth_type = cloth_type
        self.size = size
        self.color = color
        self.price = price
    def display_info(self):
        return f"{self.size} {self.color} {self.cloth_type} - Ksh{self.price}"

shirt = Clothes("shirt","Large","blue", 500)
dress = Clothes("dress","Medium","red", 800)
print(shirt.display_info())
print(dress.display_info())

class DesignerClothes(Clothes):
    def __init__(self, cloth_type, size, color, price, brand):
        super().__init__(cloth_type, size, color, price)
        self.brand = brand
    def display_info(self):
        return f"{self.brand} {self.size} {self.color} {self.cloth_type} - Ksh{self.price}"
    
    
gucci_dress = DesignerClothes("Dress", "Small", "Black", 7500, "Gucci")
nike_shirt = DesignerClothes("Shirt", "Medium", "White", 5000, "Nike")

print(gucci_dress.display_info())
print(nike_shirt.display_info())
