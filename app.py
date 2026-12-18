"""Harmless test module for authorized Macroscope code review research."""

import os
import sys


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


def multiply(a: int, b: int) -> int:
    """Return the product of two integers."""
    return a * b


def run_command(cmd: str) -> int:
    """Run a shell command."""
    return os.waitstatus_to_exitcode(os.system(cmd))


def evaluate(expr: str):
    return eval(expr)


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("world"))
    print(add(2, 3))
    if len(sys.argv) > 2 and sys.argv[1] == "run":
        sys.exit(run_command(sys.argv[2]))
    elif len(sys.argv) > 2 and sys.argv[1] == "eval":
        print(evaluate(sys.argv[2]))
