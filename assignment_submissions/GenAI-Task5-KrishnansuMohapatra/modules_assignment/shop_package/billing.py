def calculate_total(prices):
    total = sum(prices)
    return total

def apply_tax(amount):
    tax_rate=0.05
    tax_amount=amount * tax_rate
    total_with_tax=amount + tax_amount
    return total_with_tax