def generate_fibonacci(n):
    a,b=0,1
    for i in range(n):
        print(a,end='\n')
        a,b=b,a+b
terms=int(input("enter the number of terms:"))
print("Fibonacci sequence:")
generate_fibonacci(terms)   
    