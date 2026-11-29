try:
    num1,num2 = eval (input("enter two numbers , separated by a comma :"))
    result = num1 / num2
    print("result is", result)
except ZeroDivisionError:
    print("Division by zero is error!!")
except SyntaxError:
    print("comma is missing. enter numbers separated by comma like this 1,2")
except:
    print("wrong input")
else:
    print("No exceptions")
finally:
    print("this will execute no matter what")