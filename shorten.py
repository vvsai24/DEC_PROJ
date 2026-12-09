import random
import string

def make_short_code():
    alphabet = string.ascii_letters + string.digits
    code = "".join(random.choices(alphabet, k=5))
    return code

long_url = "https://placement.iitk.ac.in/some/very/long/path"
short_code = make_short_code()

print("Long URL :", long_url)
print("Short code:", short_code)
print("Short URL :", "http://localhost:8000/" + short_code)
