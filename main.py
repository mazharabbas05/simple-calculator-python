try:
    a=int(input("Enter a number: "))
    b=int(input("Enter another number: "))
    print("What kind of operations do you want to perform? Press + for addition\n - for subtraction\n * for multiplication\n / for division")
    o=input("Enter the operation you want to perform: ")
    match o:
        case "+":
            print(f"The sum of {a} and {b} is: {a+b}")
        case "-":
            print(f"The difference of {a} and {b} is: {a-b}")
        case "*":
            print(f"The product of {a} and {b} is: {a*b}")
        case "/":
            print(f"The quotient of {a} and {b} is: {a/b}")
        case default:
            print("Invalid operation. Please enter a valid operation.")
except ValueError:
    print("Please enter valid integers.")