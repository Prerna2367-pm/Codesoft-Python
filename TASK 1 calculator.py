 # A simple calculator program in Python

def add(x, y):
    """This function adds two numbers."""
    return x + y

def subtract(x, y):
    """This function subtracts two numbers."""
    return x - y

def multiply(x, y):
    """This function multiplies two numbers."""
    return x * y

def divide(x, y):
    """This function divides two numbers."""
    # Handle the case of division by zero
    if y == 0:
        return "Error! Cannot divide by zero."
    return x / y

def main():
    """Main function to run the calculator program."""
    print("Welcome to the simple calculator!")

    # Use a loop to allow the user to perform multiple calculations
    while True:
        try:
            # Get the first number from the user
            num1 = float(input("Enter the first number: "))
            
            # Get the operation choice
            op = input("Enter an operation (+, -, *, /): ")
            
            # Get the second number from the user
            num2 = float(input("Enter the second number: "))
            
            result = None
            
            if op == '+':
                result = add(num1, num2)
            elif op == '-':
                result = subtract(num1, num2)
            elif op == '*':
                result = multiply(num1, num2)
            elif op == '/':
                result = divide(num1, num2)
            else:
                print("Invalid operator. Please use one of: +, -, *, /")
                continue # Skip the rest of the loop and start over
                
            print(f"Result: {result}")

        except ValueError:
            print("Invalid input. Please enter a valid number.")
        
        # Ask the user if they want to perform another calculation
        play_again = input("Do you want to perform another calculation? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for using the calculator! Goodbye.")
            break

if __name__ == "__main__":
    main()
