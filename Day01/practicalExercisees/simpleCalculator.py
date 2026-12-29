print("A simple Calculator implementaion")

operation = input("Enter operation(ADD,SUB,NMUL,DIV):")
operand1 = int(input("Enter operand1:"))
operand2 = int(input("Enter operand2:"))

match(operation):
    case 'ADD': print(f"Sum = {operand1 + operand2}")
    case 'SUB': print(f"Differnce = {operand1 - operand2}")
    case 'MUL': print(f"Product = {operand1 * operand2}")
    case 'DIV': print(f"Division = {operand1 / operand2}")
    case _: print("Invalid Operation!")
