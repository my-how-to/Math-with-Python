# ============================================================
#                LESSON - FACTORIALS (BASICS)
# ============================================================
# Author: Alexandru Petrenco (with AI assistance from OpenAI GPT-5)
#
# Description:
#   Iterative factorial example with simple control flow and
#   small output test.

from typing import Optional

# -----------------------------
# 1. Iterative factorial
# -----------------------------

def factorial_value(n: int) -> Optional[int]:
    # Return None for invalid (negative) input
    if n < 0:
        return None
    # By definition, 0! = 1
    if n == 0:
        return 1

    product = 1
    for k in range(2, n + 1):
        product *= k
    return product


# Simple test output
for i in range(0, 10):
    print(i, "->", factorial_value(i))
