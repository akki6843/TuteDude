''' 
**Problem Statement**

You are working as a Python Developer for a small utility tools team. The company wants to organize code into **modules** and **packages** to make the project reusable and scalable. Your task is to create simple modules, import them, and organize them into a package.

**This assignment focuses ONLY on:**
- Creating Python modules (.py files)
- Importing modules
- Creating packages using __init__.py
- Using from module import function and import module
- Keeping the assignment simple and beginner-friendly

No OOP, no file handling (beyond the required .py creation), no exceptions.

**(Complete all tasks in a structured folder)**
Your final folder structure should look like:
```
modules_assignment/
main.py
Math_utils.py
string_utils.py
shop_package/
__init__.py
discount.py
billing.py
```

**Restrictions:**
- Do NOT use OOP, exceptions, or file I/O beyond creating .py files.
- Keep function logic simple.
- Focus is on understanding modules & packages ONLY.

'''

import math_utils as mu
import string_utils as su


import shop_package.discount as disc 
from shop_package.billing import calculate_total




print("Testing math_utils module:")
print("Add: 5 + 3 =", mu.add(5, 3))
print("Subtract: 5 - 3 =", mu.subtract(5, 3))
print("Square: 4^2 =", mu.square(4))


print("Testing string_utils module:")
print("Capitalize words: 'hello world' =", su.capitalize_words("hello world"))
print("Reverse string: 'hello world' =", su.reverse_string("hello world"))
print("Word count: 'hello world' =", su.word_count("hello world"))

print("Testing discount module:")   
print(disc.apply_discount(1000, 10))  # Apply a 10% discount to 1000
print(calculate_total([100, 200, 300]))  # Calculate total of a list of prices