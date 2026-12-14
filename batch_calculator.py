"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):

    error_code = ""
    status = "OK"
    result = ""

    try: 
        a_text = float(a_text)
        b_text = float(b_text)
    except:
        status = "ERROR"
        error_code = "INVALID_NUMBER"

    else:
        if operation == "/":

            if b_text == 0:
                status = "ERROR"
                error_code = "DIVISION_BY_ZERO"
            else:
                result = divide(a_text,b_text)

        elif operation == "+":
            result = add(a_text, b_text)
        
        elif operation == "-":
            result = subtract(a_text,b_text)

        elif operation == "*":
            result = multiply(a_text,b_text)

        else:
            status = "ERROR"
            error_code = "UNKNOWN_OPERATION"
        
    return status, result, error_code
