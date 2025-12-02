operator=input("Enter operator (+ - * / %): ")
x=float(input("Enter the 1st number"))
y=float(input("Enter the 2nd number"))

if operator== "+":
    result=x+y
    print(result)
elif operator== "-":
    result=x-y
    print(result)
elif operator== "*":
    result=x*y
    print(result)
elif operator== "/":
    result=x/y
    print(result)
elif operator== "%":
    result=x%y
    print(result)
else:
    print(f"{operator} is not a valid operator")





