class Student:
    def __init__(self, name:str, grades:list):
        self.name = name
        self.grades = grades

    def __add__(self, oth):
        rs = self.grades + oth.grades
        return rs
        
    

s1 = Student("Ali", ['60', '75', '99'])
s2 = Student("Vali", ['44', '55', '66'])

rs = s1 + s2

print(rs)
        