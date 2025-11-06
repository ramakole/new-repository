



try:
    n=int(input("Enter a number : "))
    print(10/n)
except ZeroDivisionError:
    print("Cannot divided by zero!")
except ValueError:
    print("Invalid input ")
else:
    print("No exceptions occured")
finally:
    print("Execution completed")



try:
    x=10/0
except ZeroDivisionError:
    print("Cannot divide by Zero")
    
