class onlineShopping:
    def __init__(self, product, prize, color, qlty, category):
        self.product = product
        self.prize = prize
        self.color = color
        self.qlty = qlty
        self.category = category

    def display(self):
        print("Product:", self.product)
        print("Prize:", self.prize)
        print("Color:", self.color)
        print("Quality:", self.qlty)
        print("Category:", self.category)

class mobile(onlineShopping):

    def Mobile(self):
        print("This is a mobile")
    def dress(self):
        print("This is a dress")
    def Laptop(self):
        print("This is a laptop")

s1 = mobile("Samsung", 25000, "Green", 4, "Electronics")
s1.display()
s1.Mobile()