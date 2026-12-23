# Half done. Replace each ____ and run it again.
def is_number(text: str) -> bool:
    """Return True if the text can be read as a number."""
    try:
        float(____)         # 1. What are we trying to read?
        return True
    except ValueError:
        return ____         # 2. What do we answer when it is not a number?


print(is_number("3"))
print(is_number("two"))
