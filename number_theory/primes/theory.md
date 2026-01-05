# Primes: a gentle introduction

A **prime number** is a whole number greater than 1 that has exactly two positive divisors: 1 and itself.

- Prime: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, ...
- Composite: 4 = 2 x 2, 6 = 2 x 3, 8 = 2 x 2 x 2, 9 = 3 x 3, ...
- Note: **1 is not prime** because it has only one divisor.

## Simple examples

- 2 is prime because its only divisors are 1 and 2.
- 15 is not prime because it is divisible by 3 and 5.
- 21 is not prime because it is divisible by 3 and 7.

## Useful facts (informal)

- **Fundamental Theorem of Arithmetic**: every integer greater than 1 can be written as a product of primes, and this factorization is unique (up to order).
- **There are infinitely many primes** (a classic proof by Euclid).
- **Primes get rarer** as numbers grow, but they never stop.

## How to check if a number is prime

The basic method is **trial division**:

1. Try dividing by 2, 3, 4, ...
2. If any divisor works, the number is composite.
3. If none work (up to the square root), it is prime.

In code, we only need to check divisors up to `sqrt(n)` because if `n = a * b`, one of `a` or `b` must be at most `sqrt(n)`.
