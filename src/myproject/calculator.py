from utils import validate_number
class Calculator:
	def add(a, b):
		a = validate_number(a)
		b = validate_number(b)
		return a + b
	
	
	def subtract(a: float, b: float) -> float:
		return a - b
	
	
	def multiply(a: float, b: float) -> float:
		return a * b
		
		
	def divide(a: float, b: float) -> float:
		if b == 0:
			return "error"
		return a / b 
