import random, string

chars = string.ascii_letters + string.digits + string.punctuation
print("".join(random.choices(chars, k=12)))
