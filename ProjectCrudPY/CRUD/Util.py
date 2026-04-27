import random
import string

def random_string(panjang):
    str= "".join(random.choice(string.ascii_letters) for i in range (panjang))
    return str