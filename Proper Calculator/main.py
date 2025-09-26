import art
print(art.logo)
"""
The four functions here are declared
"""
def add(n1, n2):
    return n1 + n2

def subtract(n1,n2):
    return n1-n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2

#TODO : 2
operation_dict = {
    "+" : add,
    "-":subtract,
    "*":multiply,
    "/" : divide
}
# print(operation_dict["*"](4,8))
def calculate():
    first_input = float(input("Enter the first number : "))
    should_continue = True

    while should_continue:
        for key in operation_dict:
            print(key)
        user_operation = input("Pick an operation : ")
        second_input = float(input("What is the second number : "))
        result = operation_dict[user_operation](first_input, second_input)
        print(f"{first_input} {user_operation} {second_input} = {result}")
        choice = input(
            f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ").lower()
        if choice == "y":
            first_input = result
        else:
            should_continue = False
            print("\n"*20)
            print(art.logo)
            calculate()
calculate()




