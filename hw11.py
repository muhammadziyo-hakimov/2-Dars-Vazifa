l = []
class Student:
    def __init__(self, name, age:int, mark:int):
        self.name = name
        self.age = age
        self.mark = mark
        l.append(self)
    
    def __repr__(self):
        return self.name
    

s1 = Student("Ali", 13, 80)
s2 = Student("Vali", 15, 60)
s3 = Student("Halim", 12, 70)
s4 = Student("Ziyo", 11, 19)
mx = l[0]
ag = l[0]
for i in l:
    if i.mark > mx.mark:
        mx = i

    if i.age > ag.age:
        ag = i


print(f"Eng katta o'quvchi: {ag}, eng a'lochi o'quvchi: {mx}")

