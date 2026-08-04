# Accept two user inputs from user and then accept any operator (+,-,*,/,%) according to the operator provided execute the necessary operation.
""" eg: num1 = 10
        num2 = 20
        
        opertor = + 
        
        then result = 30
         """ 

Number1 = int(input("Enter any number: "))
Number2 = int(input("Enter any number: "))

Operator = input("Enter any operator(+, -, *, /, %): ")

if Operator == "+" :
    print(f"Number 1 + Number 2 = {Number1 + Number2}")
elif Operator == "-" :
    print(f"Number 1 - Number 2 = {Number1 - Number2}")
elif Operator == "*" :
    print(f"Number 1 * Number 2 = {Number1 * Number2}")
elif Operator == "/" :
    print(f"Number 1 / Number 2 = {Number1 / Number2}")
elif Operator == "%" :
    print(f"Number 1 % Number 2 = {Number1 % Number2}")
else:
    print("Enter valid Operators")
