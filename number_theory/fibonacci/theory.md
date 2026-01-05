# Fibonacci Numbers

The **Fibonacci sequence** is a list of numbers where each term is the sum of the two previous terms.
It starts with:

- 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

## Definition

Let `F(n)` be the n-th Fibonacci number.

- `F(0) = 0`
- `F(1) = 1`
- `F(n) = F(n - 1) + F(n - 2)` for `n >= 2`

## Small example

- `F(2) = 1` because `F(1) + F(0) = 1 + 0`
- `F(3) = 2` because `F(2) + F(1) = 1 + 1`
- `F(4) = 3` because `F(3) + F(2) = 2 + 1`

## Simple code idea (iterative)

```python
def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

## Common uses

- modeling growth patterns (simplified)
- recursion and dynamic programming examples
- algorithm practice and sequence analysis

## History (Fibonacci and the sequence)

The sequence became widely known in Europe through **Leonardo of Pisa**, nicknamed **Fibonacci**.
In his 1202 book *Liber Abaci*, he included a problem about rabbit population growth.
The problem setup leads to the recurrence we now call the Fibonacci sequence.

He did not “invent” the sequence from nothing. Similar sequences were described earlier in
Indian mathematics, especially in work on poetic meters. Fibonacci’s contribution was to
popularize the ideas in Europe through his book and practical examples.
