# Modules & Packages Assignment

A simple Python project demonstrating how to create **modules**, import them, and organize them into a **package**. Built for beginners — no OOP, no exceptions, no file handling beyond the required `.py` files.

## Folder Structure

```
modules_assignment/
├── main.py
├── Math_utils.py
├── string_utils.py
└── shop_package/
    ├── __init__.py
    ├── discount.py
    └── billing.py
```
## NOTE : I use Intellisense and wisper-flow (speech-to-text) model for documentations

## What's Inside

### `Math_utils.py`
Basic math operations:
- `add(a, b)`
- `subtract(a, b)`
- `square(a)`

### `string_utils.py`
Basic string operations:
- `capitalize_words(text)`
- `reverse_string(text)`
- `count_words(text)`


### `shop_package/`
A package with two sub-modules:

**`discount.py`**
- `apply_discount(price: float, percent: float)`
- `flat_discount_price(price: float, discount_amount: float = 50.0)`

**`billing.py`**
- `calculate_total(prices)`
- `apply_tax(amount, tax_rate=5)`

### `main.py`
Ties everything together and demonstrates three import styles:
```python
import math_utils as mu
import string_utils as su
import shop_package.discount as disc 
from shop_package.billing import calculate_total
```

## How to Run

1. Make sure you have Python 3 installed.
2. Navigate to the project folder:
   ```
   cd modules_assignment
   ```
3. Run the main file:
   ```
   python main.py
   ```
