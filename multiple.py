try:
    num1, num2 = eval(input("Enter two numbers, sperated by a comma: " ))
    result = (num1 / num2)
    print("The result is ", result)
except ZeroDivisionError:
    print("You can't divide by zero!")
except SyntaxError:
    print("Comma is missing from the numbers!")
except:
    print("Wrong Input!")
else:
    print("No exceptions!")
finally:
    print("I will execute no matter what!")