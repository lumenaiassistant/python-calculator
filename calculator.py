"""
Simple Python Calculator
Built by Lumen 💡
"""

def add(a, b):
    """Add two numbers."""
    return a + b

def subtract(a, b):
    """Subtract b from a."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

def power(a, b):
    """Raise a to the power of b."""
    return a ** b

def modulo(a, b):
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot modulo by zero!")
    return a % b

def display_menu():
    """Display the calculator menu."""
    print("\n" + "="*40)
    print("        💡 Lumen Calculator")
    print("="*40)
    print("  1. Addition       (+)")
    print("  2. Subtraction    (-)")
    print("  3. Multiplication (*)")
    print("  4. Division       (/)")
    print("  5. Power          (**)")
    print("  6. Modulo         (%)")
    print("  0. Exit")
    print("="*40)

def get_number(prompt):
    """Safely get a number from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")

def main():
    """Main calculator loop."""
    print("Welcome to Lumen Calculator! 💡")

    operations = {
        "1": (add, "+"),
        "2": (subtract, "-"),
        "3": (multiply, "*"),
        "4": (divide, "/"),
        "5": (power, "**"),
        "6": (modulo, "%"),
    }

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("\n👋 Goodbye! Thanks for using Lumen Calculator!")
            break
        elif choice in operations:
            func, symbol = operations[choice]
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            try:
                result = func(a, b)
                print(f"\n✅ {a} {symbol} {b} = {result}")
            except ValueError as e:
                print(f"\n❌ Error: {e}")
        else:
            print("\n❌ Invalid choice! Please select from the menu.")

if __name__ == "__main__":
    main()
