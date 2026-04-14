def is_prime(n):
    """
    Check if a number is prime.
    A prime number is greater than 1 and has no positive divisors other than 1 and itself.
    """
    if n <= 1:
        return False  # Numbers <= 1 are not prime
    if n <= 3:
        return True  # 2 and 3 are prime
    if n % 2 == 0 or n % 3 == 0:
        return False  # Even numbers > 2 and multiples of 3 are not prime
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False  # Check divisibility by i and i+2 (skipping multiples of 2 and 3)
        i += 6  # Increment by 6 to check next potential factors
    return True

# Example usage
numbers = [17, 18, 19, 20]
for num in numbers:
    if is_prime(num):
        print(f"{num} is a prime number")
    else:
        print(f"{num} is not a prime number")