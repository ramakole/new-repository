class NegativeNumberError(Exception):
    pass
def check_number(num):
    if num<0:
        raise NegativeNumberError("Do not enter Zero")
    else:
        print("Number is valid")
try:
    check_number(-10)
except NegativeNumberError as e:
    print(f"Error:{e}")
