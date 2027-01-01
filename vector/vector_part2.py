import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np

    return mo, np


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Vectors part 2

    - norm
    - unit vector
    - dot product
    - hadamard product
    - orthogonal decomposition
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Norm

    Vector norm or magnitude is the length of the vector. Note that this is not using len function which gives number of elements in the array which is same as the vector dimension.
    """)


@app.cell
def _(np):
    _v1 = np.array([3, 4])
    print(f"{_v1 = }")

    print("elementwise power")
    print(f"{_v1**2 = }")

    _v1_norm = np.sqrt(np.sum(_v1**2))
    print(f"{_v1_norm = }")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    directly using linalg module in numpy
    """)


@app.cell
def _(np):
    _v1 = np.array([3, 4])
    _v2 = np.array([1, 2, 3, -2])

    print(f"{_v1 = }")
    print(f"{np.linalg.norm(_v1) = }")

    print(f"{_v2 = }")
    print(f"{np.linalg.norm(_v2) = }")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Unit vectors

    vectors with norm 1
    - $||\vec{v}|| = 1$
    """)


@app.cell
def _(np):
    _v = np.array([1, 2, 3])

    _unit_vector = _v / np.linalg.norm(_v)
    print(f"{_unit_vector = }")
    print(f"Norm of the unit vector {np.linalg.norm(_unit_vector)}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Visualize unit vector
    """)


@app.cell
def _(np):
    import matplotlib.pyplot as plt

    _v = np.array([3, 4])

    fig, ax = plt.subplots(1)

    ax.quiver(*_v, scale_units="xy", scale=1, angles="xy")
    ax.set_xlim(-2, 5)
    ax.set_ylim(-2, 5)
    ax.set_aspect("equal")
    ax.grid()
    ax


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
