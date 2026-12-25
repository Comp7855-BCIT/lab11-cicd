"""Tiny sample module for practising the Lab 11 CI workflow."""


def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b
