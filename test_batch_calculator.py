from batch_calculator import process_calculation

def test_unknown_operator():
	assert process_calculation("ads", "5", "6") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
	assert process_calculation("subtract", "c", "2") == ("ERROR", "", "INVALID_NUMBER")

def test_division_by_zero():
	assert process_calculation("divide", "5", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_white_space():
	assert process_calculation(" add ", " 3 ", " 6 ") == ("OK", 9.0, "")

def test_negative():
	assert process_calculation("multiply", "-3", "2") == ("OK", -6.0, "")

def test_batch_multiply():
	assert process_calculation("multiply", "3", "15") == ("OK", 45.0, "")

def test_batch_divide():
	assert process_calculation("divide", "12", "3") == ("OK", 4.0 , "")

def test_batch_subtract():
	assert process_calculation("subtract", "9.5", "4.2") == ("OK", 5.3 , "")

def test_batch_add():
	assert process_calculation("add", "7", "8") == ("OK", 15.0 , "")

def test_unknown_priority():
	assert process_calculation("asd", "ab", "cd") == ("ERROR", "", "UNKNOWN_OPERATION")