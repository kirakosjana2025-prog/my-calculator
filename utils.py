def validate_number(value: any) -> float:
	if value is int or float:
		return float(value)
	else:
		raise ValueError
		
		
def format_result(result: float, decimals: int = 2) -> str:
	return f"{result:.{decimals}f}"
 
