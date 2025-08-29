class Student:
    def __init__(self, name:str, marks:list):
        self.name = name
        self.marks = marks

    def __ge__(self, other):
        return (sum(self.marks) / len(self.marks)) >= (sum(other.marks) / len(other.marks)) 
    


s1 = Student("Ali", [20, 45, 77])
s2 = Student("VAli", [24, 65, 97])

print(s2 >= s1)