from random import *

b = True
while b:
    a = int(input("1 - Tosh, 2 - Qaychi, 3 - Qog'oz: "))

    n = randint(1, 3)
    nl = ''
    if n == 1:
        nl = "Tosh"
    elif n == 2:
        nl = 'Qaychi'
    else:
        nl = "Qog'oz"

    if n == a:
        print('Durrang!')
    elif n == 1 and a == 2 or n == 2 and a == 3 or n == 3 and a == 1:
        print(f"Yutqazdingiz! Biz {nl} chiqardik!")
    else:
        print(f"Siz Yutdingiz! Biz {nl} chiqardik!")

    print("Yana o'ynaymizmi?")

    j = input("Ha/Yo'q: ")

    if j.lower() == 'ha':
        pass
    else:
        b = False