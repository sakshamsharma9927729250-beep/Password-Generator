import random
import string
lc = string.ascii_lowercase
uc = string.ascii_uppercase
dg = string.digits
sy = "@#$%^&*!<>?_+-"",.:;/\|{}[]"
all_char = lc + uc + dg + sy
lenght = int(input("Enter lenght of Password : "))
password = "".join(random.choice(all_char) for _ in range(lenght))
print("Generated password is : ",password)