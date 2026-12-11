# Create a decorator function to perform division operation for validating given numbers and return proper result?
'''
def decorator(func):
    def wrapper(a, b):       
        try:
            result = func(a, b)
            return result
        except ZeroDivisionError:
            return "Number can't Divide by Zero"
    return wrapper
    

@decorator
def div(a, b):
    result = a / b
    return result

result = div(10, 0)
print(result)
'''

#  Create a decorator function to convert given input data into uppercase? 
'''
def decorator(func):
    def wrapper(a):
        result = func(a).upper()
        return result
    return wrapper

@decorator
def UpperCase(a):
    return a

data = "hello python"
result = UpperCase(data)
print(result)
'''