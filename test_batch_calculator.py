from batch_calculator import process_calculation

def test_unknown_operator():
	assert process_calculation(".", "5", "6") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
	assert process_calculation("/", "a", "2") == ("ERROR", "", "INVALID_NUMBER")

def test_division_by_zero():
	assert process_calculation("/", "6", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_valid_input():
	assert process_calculation("+", "3", "2") == ("OK", 5.0, "")

