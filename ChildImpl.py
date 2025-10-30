from oopsDemo import Calculator


class ChildImpl(Calculator):
    num2=200
    def __init__(self):
        Calculator.__init__(self, 2, 10)


    def getCompleteData(self):
        return self.num2 + Calculator.num + Calculator.summation(self)

    def test2(self):
        print("test2")
obj= ChildImpl()
print(obj.getCompleteData())