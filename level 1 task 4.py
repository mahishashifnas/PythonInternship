num1=float(input("enter first number:"))
operator=input("enter operator(+,-,*,/,%):")
num2=float(input("enter second number:"))
if operator =="+":
    result=num1 + num2
    print("Result:",result)
elif operator =="-":
    result=num1 - num2
    print("Result:",result)
elif operator =="*":
    result=num1 * num2
    print("Result:",result)
elif operator =="/":
    if num2!=0:
        result=num1/num2
        print("Result",result)
    else:
        print("error:division by zero not possible")
elif operator =="%":
    if num2!=0:
        result=num1%num2
        print("Result",result)
    else:
        print("error:modulus by zero not possible")
else:
    print("invalid operator")