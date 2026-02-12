import random
import string

length = 16

chars = (
    string.ascii_uppercase +
    string.ascii_lowercase +
    string.digits +
    "~!@#$%^&*+-/.,\\{}[]();:?<>\"'_"
)

key = ""

for i in range(length):
    key += random.choice(chars)

print(key)
