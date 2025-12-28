while True:
    a=float(input("enter number1: "))
    b=input("function:")
    C=float(input("enter number2: "))

    if b=='+':
        output=a+C
    elif b=='-':
        output=a-C
    elif b=='*':
        output=a*C
    elif b=='/':
        output=a/C
    elif b=='%':
        output=a%C
    else:
        output=print("incorrect function")
    

    print(output)