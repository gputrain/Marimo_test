# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo>=0.17.0",
#     "pyzmq",
# ]
# ///

import marimo

__generated_with = "0.18.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md("# Welcome to Marimo Test Notebook")
    mo.md("This is a test file to explore Marimo's interactive capabilities.")
    return


@app.cell
def _():
    # Variables section
    NAME = "Marimo User"
    COUNTER = 0
    NUMBERS = [1, 2, 3, 4, 5]
    return NAME, NUMBERS


@app.cell
def _(NAME, mo):
    mo.md(f"## Hello, {NAME}!")
    mo.md("Let's explore some interactive features.")
    return


@app.cell
def _():
    import random
    import math
    return (random,)


@app.cell
def _(NUMBERS, mo):
    mo.md("### Working with Data")
    mo.md(f"Here are some numbers: {NUMBERS}")
    return


@app.cell
def _(NUMBERS):
    try:
        SUM = sum(NUMBERS)
        AVERAGE = SUM / len(NUMBERS)
        SQUARES = [x**2 for x in NUMBERS]
        print(f"Sum: {SUM}")
        print(f"Average: {AVERAGE:.2f}")
        print(f"Squares: {SQUARES}")
    except Exception as e:
        print(f"Error calculating statistics: {e}")
    return


@app.cell
def _(mo, random):
    mo.md("### Interactive Random Number Generator")
    random_number = random.randint(1, 100)
    mo.md(f"**Random number:** {random_number}")
    return


@app.cell
def _(mo):
    mo.md("### Try It Out!")
    mo.md("""
    You can:
    - Edit any cell and see live updates
    - Add new cells
    - Run cells interactively
    - Export as a Python script
    """)
    return


@app.function
# Test function
def greet(name: str) -> str:
    """Simple greeting function"""
    try:
        return f"Hello, {name}! Welcome to Marimo."
    except Exception as e:
        print(f"Error in greet function: {e}")
        return ""


@app.cell
def _(NAME):
    try:
        greeting = greet(NAME)
        print(greeting)
    except Exception as e:
        print(f"Error calling greet: {e}")
    return


if __name__ == "__main__":
    app.run()
