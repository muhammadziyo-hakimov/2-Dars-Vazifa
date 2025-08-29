class Greeter:
    def __init__(self, name):
        self.name = name

    def __call__(self):
        print(f"Salom, ismim {self.name}")

    

g1 =  Greeter("Ali")


g1()