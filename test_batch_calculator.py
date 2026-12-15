from batch_calculator import process_calculation

def test_unknown_operator():
	assert process_calculation("ads", "5", "6") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
	assert process_calculation("subtract", "c", "2") == ("ERROR", "", "INVALID_NUMBER")

def test_division_by_zero():
	assert process_calculation("divide", "6", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_valid_input():
	assert process_calculation("multiply", "-3", "2") == ("OK", -6.0, "")

