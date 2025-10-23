class BasicCalculator:
    def __init__(self, a, b):
        self.firstNumber = a
        self.secondNumber = b

    def addition(self):
        return self.firstNumber + self.secondNumber

    def subtraction(self):
        return self.firstNumber - self.secondNumber

    def multiplication(self):
        return self.firstNumber * self.secondNumber

    def division(self):
        if self.secondNumber != 0:
            return self.firstNumber / self.secondNumber
        else:
            return "Division by zero is not allowed."
    def GreetUser (self, username ):
        print("Hello, "+username +" ! Welcome to the Python course.")

    def CalculateAverage(self, num1, num2, num3):
        sumi=(num1+num2+num3)/3
        print("Calculated average is: ", sumi)

# Demonstration
calc = BasicCalculator(10, 5)
print("Addition: 10 + 5 = ", calc.addition())
print("Subtraction:", calc.subtraction())
print("Multiplication:", calc.multiplication())
print("Division:", calc.division())


calc.GreetUser("John")




calc.CalculateAverage(10,20,30)

# Demonstration
calc = BasicCalculator(10, 5)
print("Addition: 10 + 5 = ", calc.addition())
print("Subtraction:", calc.subtraction())
print("Multiplication:", calc.multiplication())
print("Division:", calc.division())