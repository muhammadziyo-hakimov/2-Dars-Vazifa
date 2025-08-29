class Score:
    def __init__(self, sc):
        self.sc = sc

    def __bool__(self):
        if self.sc < 60:
            return False
        else:
            return True


s1 = Score(68)

print(bool(s1))
    