def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm (recursive, no loops).
    Returns:
        int: The greatest common divisor of a and b, or None if invalid input.
    """

    # Validate input
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: Both inputs must be integers.")
        return None

    # Normalize to non-negative values
    a, b = abs(a), abs(b)

    # Edge case: gcd(0, 0) is undefined
    if a == 0 and b == 0:
        print("Error: gcd(0, 0) is undefined.")
        return None

    # Base case
    if b == 0:
        return a

    # Recursive step
    return gcd(b, a % b)


# --- Test cases ---
print(gcd(54, 24))    # Expected output: 6
print(gcd(48, 18))    # Expected output: 6
print(gcd(101, 10))   # Expected output: 1
print(gcd(-25, 10))   # Expected output: 5
print(gcd(0, 7))      # Expected output: 7
print(gcd(0, 0))      # Expected output: None + error message
print(gcd("a", 5))    # Expected output: None + error message
