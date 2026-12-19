# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 2 | Question: 2.2
operations = 0

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(values):
    global operations
    operations += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return binary_search(values, target, low, middle - 1)
    return binary_search(values, target, middle + 1, high)

def show_message(message="Default argument demonstration", *, prefix="INFO"):
    print(prefix + ":", message)

square = lambda x: x * x
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
cleaned = list(filter(lambda x: x >= 0, numbers))
evens = list(filter(lambda x: x % 2 == 0, cleaned))
print("Original:", numbers)
print("Removed negatives:", cleaned)
print("Even values:", evens)
print("Squared evens:", list(map(square, evens)))

n = int(input("Enter a non-negative integer for factorial/Fibonacci: "))
if n < 0:
    print("Please use a non-negative integer.")
else:
    print("Factorial:", factorial(n))
    print("Fibonacci:", fibonacci(n))
    print("Recursive list sum:", recursive_sum(numbers))

sorted_values = sorted(numbers)
target = int(input("Enter value to search in sorted list: "))
print("Sorted list:", sorted_values)
print("Binary search index:", binary_search(sorted_values, target))
show_message(prefix="DEMO")
print("Recursive operation count:", operations)
