value=float(input("enter the temperature value:"))
unit=input("enter the unit of measurement(C for celsius,F for fahrenheit):")
if unit.upper()=="C":
    fahrenheit=(value*9/5)+32
    print(f"{value} C is {fahrenheit:.2f} F")
elif unit.upper()=="F":
    celcius =(value -32)*5/9
    print(f"{value} F is {celcius:.2f} C")
else:
    print("invalid unit")