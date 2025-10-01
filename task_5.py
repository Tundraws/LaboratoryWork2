import math

def is_prime(n):

    if n < 2:
        return False

    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def prime_numbers(limit):
        primes = []
        for n in range(2, limit + 1):
            if is_prime(n):
                primes.append(n)
        return primes

print(f"Простые числа до 100: {prime_numbers(100)}")