def apply_discount(price, percent):
    discount_amount = price * (percent / 100)
    discounted_price = price - discount_amount
    return discounted_price

def flat_discount(price):
    discount_amount=50
    discounted_price=price - discount_amount
    return discounted_price