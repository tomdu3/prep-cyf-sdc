def hello(name: str, formal=False):
    """
    prints out a person in formal or informal way.

    Args:
        name (str): Name of the person to greet.
        formal (bool): Formal greeting, default: False

    Returns:
        None
    """
    if formal:
        print(f"Hello, {name}!")
    else:
        print(f"Hi, {name}! What's up?")


print(hello.__doc__)
