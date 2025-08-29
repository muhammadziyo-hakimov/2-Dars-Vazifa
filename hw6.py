class Person:
    def __init__(self, name:str, age:int):
        self.name = name
        self.age = age
    
    def __gt__(self,oth):
        return self.age > oth.age
    
    def __eq__(self, oth):
        return self.name.lower() == oth.name.lower()
    

p1 = Person("Ali", 24)
p2 = Person("Vali", 25)

print(p1 > p2)
print(p1 == p2)