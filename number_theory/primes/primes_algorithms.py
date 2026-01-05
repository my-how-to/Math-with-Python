# ============================================================
#          LESSON - PRIMES (ALGORITHMS & TESTS)
# ============================================================
# Author: Alexandru Petrenco (with AI assistance from OpenAI GPT-5)
#
# Description:
#   Classic algorithms for working with primes, including the
#   Sieve of Eratosthenes and probabilistic primality tests
#   (Fermat and Miller-Rabin).
#
# Contents:
#   1. Sieve of Eratosthenes
#   2. Fermat primality test (probabilistic)
#   3. Miller-Rabin test (probabilistic)

import math
import random


print("\n# -----------------------------")
print("# 1. Sieve of Eratosthenes")
print("# -----------------------------\n")


def sieve_eratosthenes(n: int) -> list[int]:
    """Return all primes <= n using the Sieve of Eratosthenes."""
    if n < 2:
        return []

    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False

    for p in range(2, int(math.isqrt(n)) + 1):
        if is_prime[p]:
            step_start = p * p
            for multiple in range(step_start, n + 1, p):
                is_prime[multiple] = False

    return [i for i, flag in enumerate(is_prime) if flag]


print("Primes up to 50 (sieve):", sieve_eratosthenes(50))

print("\n# -----------------------------")
print("# 2. Fermat primality test")
print("# -----------------------------\n")


def is_prime_fermat(n: int, k: int = 5) -> bool:
    """Probabilistic Fermat primality test.

    Returns False for sure if composite. Returns True for probable prime.
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    for _ in range(k):
        a = random.randrange(2, n - 1)
        if pow(a, n - 1, n) != 1:
            return False
    return True


for n in [561, 1105, 1729, 97, 101]:
    print(f"{n} Fermat?", is_prime_fermat(n))

print("\n# -----------------------------")
print("# 3. Miller-Rabin test")
print("# -----------------------------\n")


def _decompose(n: int) -> tuple[int, int]:
    """Write n-1 as d * 2^s with d odd."""
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    return d, s


def is_prime_miller_rabin(n: int, k: int = 5) -> bool:
    """Probabilistic Miller-Rabin test.

    Returns False for sure if composite. Returns True for probable prime.
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    d, s = _decompose(n)

    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


for n in [561, 1105, 1729, 97, 101]:
    print(f"{n} Miller-Rabin?", is_prime_miller_rabin(n))
