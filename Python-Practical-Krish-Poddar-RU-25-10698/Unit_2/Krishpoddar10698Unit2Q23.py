# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    """Raised when square root is requested for a negative number."""

history = []

def calculate(operation, a, b=None):
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        return a / b
    if operation == "power":
        return a ** b
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot calculate square root of a negative number.")
        return math.sqrt(a)
    if operation == "log":
        return math.log(a)
    if operation in ("sin", "cos", "tan"):
        return getattr(math, operation)(math.radians(a))
    raise ValueError("Unknown operation")

while True:
    operation = input("\nOperation (+, -, *, /, power, sqrt, log, sin, cos, tan, exit): ").lower()
    if operation == "exit":
        break
    try:
        first = float(input("First value: "))
        second = None
        if operation in ("+", "-", "*", "/", "power"):
            second = float(input("Second value: "))
        result = calculate(operation, first, second)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append({"operation": operation, "input1": first, "input2": second, "result": result})
    finally:
        print("Audit status: calculator operation completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
