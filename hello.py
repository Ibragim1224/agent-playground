"""A tiny example script that builds a friendly greeting."""


def greet(name):
    """Return a greeting for the given name, e.g. greet("Ada") -> "Hello, Ada!"."""
    return f"Hello, {name}!"


# This block only runs when the file is executed directly
# (python hello.py), not when it is imported by another file or a test.
if __name__ == "__main__":
    print(greet("World"))
