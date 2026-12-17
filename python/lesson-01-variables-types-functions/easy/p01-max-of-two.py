"""
LESSON 01 — Variables, Types & Functions
EASY P01 — Max of Two Numbers
============================================

CONCEPT:
  A function takes inputs (parameters) and gives back a result with
  `return`. To compare two values you use an `if` statement: if the
  first is bigger, return it, otherwise return the second.

PROBLEM:
  Write a function `max_of_two(a: int, b: int) -> int` that returns
  the larger of the two integers. If they are equal, return either one.
  Do NOT use the built-in max() — write the comparison yourself.

TRY THIS INPUT:
  ```python
  print(max_of_two(3, 7))
  print(max_of_two(10, 5))
  print(max_of_two(4, 4))
  ```

EXPECTED OUTPUT:
  ```
  7
  10
  4
  ```

CHECK: python3 check.py easy/p01
"""

# === WRITE YOUR CODE BELOW ===
# TODO: Write your solution from scratch.
input_a : int = int(input("Enter first number: "))
input_b : int = int(input("Enter second number: "))

def greater_of_two(a:int , b:int) -> int:
  try:
     if a> b:
        print(f"{a} is greater than {b}")
        return a
        
     elif b > a:
          print(f"{b} is greater than {a}")
          return b   
  except Exception as e:
     print(e)

greater_of_two(input_a, input_b)
