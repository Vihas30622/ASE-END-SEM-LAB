from greeting import greet


def test_greet_uses_the_provided_name():
    assert greet("Ada") == "Hello, Ada!"
