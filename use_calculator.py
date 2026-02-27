from calculator import Calculator
from utils import validate_number, format_result

calc = Calculator()
a = 10.19302948
b = 20

a = validate_number(a)
b = validate_number(b)

x1 = calc.add(a, b)
x2 = calc.subtract(a, b)
x3 = calc.multiply(a, b)
x4 = calc.divide(a, b)

x1 = validate_number(x1)
x2 = validate_number(x2)
x3 = validate_number(x3)
x4 = validate_number(x4)
print(x1, x2, x3, x4)