class Rect:
    def __init__(self, len, wid):
        self.len = len
        self.wid = wid

    def __eq__(self, other):
        if self.len == other.len and self.wid == other.wid:
            return "Teng"
        else:
            return "Teng emas!"
        

r1 = Rect(15, 20)
r2 = Rect(16, 20)

print(r1 == r2)