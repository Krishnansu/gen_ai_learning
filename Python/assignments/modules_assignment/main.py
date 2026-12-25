import math_utils
from math_utils import square
import string_utils
import shop_package.discount as disc
from shop_package.billing import calculate_total

a = 5
b = 8
c= math_utils.add(a, b)
d= math_utils.subtract(a, b)
e=square(a)
print(f"Addition of {a} and {b} is: {c}")
print(f"Subtraction of {a} and {b} is: {d}")
print(f"Square of {a} is: {e}")

text = "hello world"
capitalized_text = string_utils.capitalize_words(text)
reversed_text = string_utils.reverse_string(text)
word_count = string_utils.word_count(text)

print(f"Original text: {text}")
print(f"Capitalized text: {capitalized_text}")
print(f"Reversed text: {reversed_text}")
print(f"Word count: {word_count}")

print(disc.apply_discount(1000,10))
print(calculate_total([100, 200, 300]))