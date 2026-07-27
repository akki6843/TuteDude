'''
'''

def calculate_total(prices):
    return sum(prices)

def apply_tax(amount, tax_rate=5):
    return amount + (amount * tax_rate / 100)


if __name__ == "__main__":
    # Test the functions
    prices = [100, 200, 300]
    total = calculate_total(prices)
    total_with_tax = apply_tax(total)

    print("Testing billing module:")
    print("Total Price:", total)
    print("Total Price with Tax:", total_with_tax)
    