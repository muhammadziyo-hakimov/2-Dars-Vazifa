class Customer:
    def __init__(self, name, email, cart:list):
        self.name = name
        self.email = email
        self.cart = cart

    def add_cart(self, prd):
        self.cart.append(prd)


class Product:
    def __init__(self, name, price:int):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"{self.name} : {self.price} so'm"
    
p1 = Product("Banan", 20_000)
p2 = Product("Olma", 10_000)

c1 = Customer('Ali', "ali@gmail.com", [])
c1.add_cart(p1)
c1.add_cart(p1)
c1.add_cart(p2)

print(c1.cart)