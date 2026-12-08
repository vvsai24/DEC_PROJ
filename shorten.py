# Task 2: generate a random 5-character code for a long URL.
# Run this file with:   python shorten.py

# "import" means: load code someone else already wrote, so we can use it.
# "random" lets us pick random things. "string" has lists of letters/digits.
import random
import string


# "def" defines a function: a reusable block of code with a name.
# This one takes no input and returns a 5-character short code like "aB3xQ".
def make_short_code():
    # string.ascii_letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    # string.digits        = "0123456789"
    # Together they are all the characters we allow in a short code.
    alphabet = string.ascii_letters + string.digits

    # random.choices picks k=5 random characters from the alphabet (with repeats allowed).
    # It returns a list like ['a','B','3','x','Q'].
    chars = random.choices(alphabet, k=5)

    # "".join(chars) glues that list into a single string: "aB3xQ".
    return "".join(chars)


# This block only runs when you execute the file directly (python shorten.py),
# not when another file imports this one. Standard Python pattern.
if __name__ == "__main__":
    # A sample long URL. Later (Task 3) users will send their own.
    long_url = "https://placement.iitk.ac.in/some/very/long/path?id=12345"

    # Call our function to get a code.
    code = make_short_code()

    # f"..." is an f-string: it plugs variables into the text between the quotes.
    print(f"Long URL : {long_url}")
    print(f"Short code: {code}")
    print(f"Short URL : http://localhost:8000/{code}")
