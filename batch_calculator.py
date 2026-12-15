"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):

    error_code = ""
    status = "OK"
    result = ""
    
    operation= operation.strip()
    a_text= a_text.strip()
    b_text= b_text.strip()
    errorfound= False

    if operation not in ("add","divide","subtract","multiply"):
        status = "ERROR"
        error_code = "UNKNOWN_OPERATION"
        errorfound= True
    else:
        try: 
            a_text = float(a_text)
            b_text = float(b_text)
        except:
            status = "ERROR"
            error_code = "INVALID_NUMBER"
            errorfound= True

    if operation == "divide" and not errorfound:
        if b_text == 0:
            status = "ERROR"
            error_code = "DIVISION_BY_ZERO"
        else:
            result = divide(a_text,b_text)

    elif operation == "add" and not errorfound:
        result = add(a_text, b_text)
    
    elif operation == "subtract" and not errorfound:
        result = subtract(a_text,b_text)

    elif operation == "multiply" and not errorfound:
        result = multiply(a_text,b_text)


    return status, result, error_code
