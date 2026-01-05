# ============================================================
#                 LESSON - PRIMES (BASICS)
# ============================================================
# Author: Alexandru Petrenco (with AI assistance from OpenAI GPT-5)
#
# Description:
#   A gentle introduction to prime numbers and simple Python tools
#   to work with them. Includes trial division, listing primes, and
#   prime factorization.
#
# Contents:
#   1. What is a prime?
#   2. Trial division primality test
#   3. Listing primes up to N
#   4. Prime factorization

import math


# -----------------------------
# 1. What is a prime?
# -----------------------------
# A prime has exactly two positive divisors: 1 and itself.
# 1 is not prime.

print("\n# -----------------------------")
print("# 2. Trial division primality test")
print("# -----------------------------\n")


def is_prime_simple(n: int) -> bool:
    """Return True if n is prime using trial division."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = int(math.isqrt(n))
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


print("Is 29 prime?", is_prime_simple(29))
print("Is 30 prime?", is_prime_simple(30))

print("\n# -----------------------------")
print("# 3. Listing primes up to N")
print("# -----------------------------\n")


def list_primes_up_to(n: int) -> list[int]:
    """Return a list of all primes <= n using trial division."""
    primes = []
    for k in range(2, n + 1):
        if is_prime_simple(k):
            primes.append(k)
    return primes


print("Primes up to 20:", list_primes_up_to(20))

print("\n# -----------------------------")
print("# 4. Prime factorization")
print("# -----------------------------\n")


def prime_factors(n: int) -> list[int]:
    """Return the prime factorization of n as a list.

    Example: 84 -> [2, 2, 3, 7]
    """
    if n < 2:
        return []

    factors = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2

    d = 3
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 2

    if n > 1:
        factors.append(n)
    return factors


print("Prime factors of 84:", prime_factors(84))
