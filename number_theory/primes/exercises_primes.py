# ============================================================
#                 LESSON - PRIMES (EXERCISES)
# ============================================================
# Author: Alexandru Petrenco (with AI assistance from OpenAI GPT-5)
#
# Description:
#   Practice problems to reinforce prime number basics.
#   Fill in the TODOs and run the file to check examples.
#
# Contents:
#   1. Count primes up to N
#   2. Next prime
#   3. Twin primes up to N

from primes_basics import is_prime_simple


print("\n# -----------------------------")
print("# 1. Count primes up to N")
print("# -----------------------------\n")


def count_primes(n: int) -> int:
    """Return how many primes are <= n.

    Example: count_primes(10) -> 4 (2, 3, 5, 7)
    """
    # TODO: implement
    raise NotImplementedError


try:
    print("count_primes(10) ->", count_primes(10))
except NotImplementedError:
    print("count_primes(10) -> TODO")

print("\n# -----------------------------")
print("# 2. Next prime")
print("# -----------------------------\n")


def next_prime(n: int) -> int:
    """Return the smallest prime >= n.

    Example: next_prime(14) -> 17
    """
    # TODO: implement
    raise NotImplementedError


try:
    print("next_prime(14) ->", next_prime(14))
except NotImplementedError:
    print("next_prime(14) -> TODO")

print("\n# -----------------------------")
print("# 3. Twin primes up to N")
print("# -----------------------------\n")


def twin_primes_up_to(n: int) -> list[tuple[int, int]]:
    """Return all twin prime pairs (p, p+2) with p+2 <= n.

    Example: twin_primes_up_to(20) -> [(3, 5), (5, 7), (11, 13), (17, 19)]
    """
    # TODO: implement
    raise NotImplementedError


try:
    print("twin_primes_up_to(20) ->", twin_primes_up_to(20))
except NotImplementedError:
    print("twin_primes_up_to(20) -> TODO")

print("\n# -----------------------------")
print("# Helper check")
print("# -----------------------------\n")

# Use the provided is_prime_simple if helpful
print("is_prime_simple(29) ->", is_prime_simple(29))
