'''
This module provides functions to apply discounts to prices.
'''

def apply_discount(price: float, percent: float) -> float:
    """
    Apply a discount to the given price.

    Parameters:
    price (float): The original price.
    percent (float): The discount percentage to apply.

    Returns:
    float: The price after applying the discount.
    """
    if percent < 0 or percent > 100:
        raise ValueError("Discount percentage must be between 0 and 100.")
    
    discount_amount = price * (percent / 100)
    discounted_price = price - discount_amount
    return discounted_price


def flat_discount_price(price: float, discount_amount: float = 50.0) -> float:
    """
    Apply a flat discount to the given price.

    Parameters:
    price (float): The original price.
    discount_amount (float): The flat discount amount to apply.

    Returns:
    float: The price after applying the flat discount.
    """
    if discount_amount < 0 or discount_amount > price:
        raise ValueError("Discount amount must be between 0 and the original price.")
    
    discounted_price = price - discount_amount
    return discounted_price


if __name__ == "__main__":
    # Test the functions
    original_price = 200.0
    discount_percent = 20.0
    flat_discount = 30.0

    print("Testing discount module:")
    print(f"Original Price: ${original_price}")
    print(f"Price after {discount_percent}% discount: ${apply_discount(original_price, discount_percent)}")
    print(f"Price after flat discount of ${flat_discount}: ${flat_discount_price(original_price, flat_discount)}")