def check_odd_even(n):
    """
    Check if a number is odd or even.
    Returns 'even' if the number is even, 'odd' if odd.
    """
    if n % 2 == 0:
        return "even"
    else:
        return "odd"

# Example usage
numbers = [10, 15, 22, 33]
for num in numbers:
    result = check_odd_even(num)
    print(f"{num} is {result}")