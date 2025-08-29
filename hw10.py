class Checker:
    def __init__(self, ls:list):
        self.ls = ls
        
    def __call__(self, obj):
        if obj in self.ls:
            print(True)
        else:
            print(False)


ch1 = Checker([45, 'list', 60, 'Ali'])

ch1('list')