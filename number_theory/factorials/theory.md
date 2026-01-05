# Factorials

The **factorial** of a non-negative integer `n` is the product of all positive integers from 1 to `n`.
It is written as `n!` (read "n factorial").

## Definition

- `0! = 1` (by definition)
- `1! = 1`
- `n! = n * (n - 1) * (n - 2) * ... * 2 * 1` for `n >= 2`

## Small examples

- `3! = 3 * 2 * 1 = 6`
- `5! = 5 * 4 * 3 * 2 * 1 = 120`

## Simple code idea (iterative)

```python
def factorial(n: int) -> int | None:
    if n < 0:
        return None
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result
```

## Common uses

- counting permutations (how many ways to arrange items)
- combinations and binomial coefficients
- probability and combinatorics problems

## History (brief)

The idea of multiplying consecutive integers appears in early combinatorics.
The factorial notation `n!` was popularized in the 19th century and is now standard
in mathematics and computer science.
