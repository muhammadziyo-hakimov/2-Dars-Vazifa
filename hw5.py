class Currenccy:
    def __init__(self, amount, cur):
        self.amount = amount
        self.cur  = cur
    def __repr__(self):
        return f"{self.amount} {self.cur}"
    
cs = ["USD", "UZS", "RUB", "TRY", "EUR", "KGS", "KZT", "JPY", "GBP"]

b = True
c = 1
l = []
while b:
    a = True
    while a:
        cur = input(f"Valyutani tanlang ({cs}): ")
        if cur in cs:
            a = False
        else:
            print("Noto'g'ri valyuta")
    an = int(input("Qiymatni kiriting: "))

    rs = Currenccy(an, cur)
    l.append(rs)
    print("Yana qo'shishni xohlaysizmi?")
    j = input("Ha/Yo'q: ")
    if j.lower() == 'ha':
        pass
    else:
        b = False

print(l)




    
        


    