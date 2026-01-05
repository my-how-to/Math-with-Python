# ============================================================
#                LESSON - FIBONACCI (BASICS)
# ============================================================
# Author: Alexandru Petrenco (with AI assistance from OpenAI GPT-5)
#
# Description:
#   Iterative Fibonacci example with simple control flow and
#   small output test.

# -----------------------------
# 1. Iterative Fibonacci
# -----------------------------

# Function to compute the nth Fibonacci number iteratively
from typing import Optional 


def fib_value(index: int) -> Optional[int]: 
    # Return None for invalid (non-positive) input
    if index < 1:
        return None
    # The first two Fibonacci numbers are 1
    if index < 3:
        return 1

    prev_a = 1
    prev_b = 1
    current = 0
    for _ in range(3, index + 1): # Start from the 3rd Fibonacci number
        current = prev_a + prev_b
        prev_a, prev_b = prev_b, current # Update previous two values
    return current


# Simple test output
for i in range(1, 20):
    print(i, "->", fib_value(i))
