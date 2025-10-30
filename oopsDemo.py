
class Calculator():
    num=100  #class variable
    def __init__(self,a,b): #parameterized constructor

        print("I am called when object is created")
        self.firstNum=a
        self.secondNum=b

    def summation(self):
        return self.firstNum + self.secondNum + self.num

    def test(self):
        print("test1")
obj= Calculator(2,3) #object creation
print(obj.summation())

obj1=Calculator(4,5) #object creation
print(obj1.summation())

