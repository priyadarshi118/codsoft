# Simple Calculator - CLI

def calculator():
    print("\n=== Simple Calculator ===\n")
    
    try:
        # User input
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        print("\nChoose operation:")
        print("+  Addition")
        print("-  Subtraction")
        print("*  Multiplication")
        print("/  Division")
        
        choice = input("\nEnter operation (+, -, *, /): ")
        
        # Calculation
        if choice == "+":
            result = num1 + num2
            print(f"\n{num1} + {num2} = {result}")
        
        elif choice == "-":
            result = num1 - num2
            print(f"\n{num1} - {num2} = {result}")
        
        elif choice == "*":
            result = num1 * num2
            print(f"\n{num1} * {num2} = {result}")
        
        elif choice == "/":
            if num2 != 0:
                result = num1 / num2
                print(f"\n{num1} / {num2} = {result}")
            else:
                print("\nError: Division by zero not allowed")
        
        else:
            print("\nError: Invalid operation selected")
    
    except ValueError:
        print("\nError: Please enter valid numbers")

# Run calculator
if __name__ == "__main__":
    calculator()
    
    # Ask if user wants to perform another calculation
    while True:
        again = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if again in ['yes', 'y']:
            calculator()
        elif again in ['no', 'n']:
            print("\nThank you for using the calculator!")
            break
        else:
            print("Please enter 'yes' or 'no'")