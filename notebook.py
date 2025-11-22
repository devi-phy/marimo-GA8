# 23f3004196@ds.study.iitm.ac.in
import marimo as mo

app = mo.App()

@app.cell
def __(mo):
    # Cell 1: Interactive Slider
    # This cell defines an interactive slider widget. The value of this slider
    # is stored in the 'number' variable, which can be accessed by other cells.
    number = mo.ui.slider(1, 10, label="Select a number:")
    return number,

@app.cell
def __(number):
    # Cell 2: Data Dependency
    # This cell's execution depends on the 'number' variable from Cell 1.
    # Whenever the slider in Cell 1 is changed, Marimo automatically re-runs this
    # cell to update the 'square' variable.
    square = number.value * number.value
    return square,

@app.cell
def __(mo, number, square):
    # Cell 3: Dynamic Markdown Output
    # This cell depends on both 'number' (from Cell 1) and 'square' (from Cell 2).
    # It generates a markdown output that displays the current values of these
    # variables. Like Cell 2, it re-runs automatically when its dependencies change.
    markdown_output = mo.md(f"""
The selected number is **{number.value}**.

The square of the number is **{square}**.
""")
    return markdown_output,

if __name__ == "__main__":
    app.run()
