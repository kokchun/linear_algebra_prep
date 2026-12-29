import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Vector
    """)


@app.cell
def _():
    import marimo as mo
    import numpy as np

    return mo, np


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Defining vectors

    - defined with np.array()
    - 1D arrays, but n-dim vectors
    - neither row or column vectors
    """)


@app.cell
def _(np):
    _v1 = np.array([1, 1])
    _v2 = np.array([-1, 5])
    _v3 = np.array([1, 1, 1, 54])

    [print(f"{v.shape = }") for v in [_v1, _v2, _v3]]

    _v1, _v2, _v3


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Row vectors

    - created with double list inside of np array [[]]
    - has shape (1,n)
    """)


@app.cell
def _(np):
    _v = np.array([[1, 2]])

    print(f"{_v = }")
    print(f"{_v.shape = }")  # 1 row and 2 cols - note still 2D vector

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Column vectors
    - has shape (n,1)
    """)


@app.cell
def _(np):
    _v = np.array([[2], [3], [1]])
    _v


@app.cell
def _(np):
    _v = np.array([2, 3, 1])
    _v[:, None]  # add another dimension


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Add vectors

    - elementwise addition
    - same definition as in linear algebra
    """)


@app.cell
def _(np):
    _v1 = np.array([1, 1])
    _v2 = np.array([-1, 5])
    print(f"{_v1 = }")
    print(f"{_v2 = }")
    print(f"{_v1 + _v2 = }")

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    it doesn't work the same using lists as the + operator does concatenation
    """)


@app.cell
def _():
    _v1 = [1, 2]
    _v2 = [1, 1]
    _v1 + _v2


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Subtracting vectors
    """)


@app.cell
def _(np):
    _v1 = np.array([2, 3])
    _v2 = np.array([4, 2])

    _v2 - _v1

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Multiply vector with scalar

    A scalar is a real number and multiplying with it `scales` the vector, i.e. elementwise multiplication
    """)


@app.cell
def _(mo):
    alpha = mo.ui.slider(
        start=-10, stop=10, step=0.5, label=r"$\alpha$", show_value=True, value=1
    )
    alpha
    return (alpha,)


@app.cell
def _(alpha, mo, np):
    _v = np.array([1, 1])

    _scaled = _v * alpha.value

    mo.md(rf"$\alpha\cdot\vec{{v}}$ = ( {_scaled[0]}, {_scaled[1]} )")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Broadcasting

    adding different dimensions -> numpy tries to broadcast it
    - note that broadcasting is a numpy feature and isn't defined in linear algebra
    """)


@app.cell
def _(np):
    _v1 = np.array([1, 2])
    _v2 = np.array([1, 2, 3, 4])

    try:
        _v1 + _v2
    except ValueError as err:
        print(err)


@app.cell
def _(np):
    _v1 = np.array([1, 4])
    _v2 = np.array([[1, 2]])

    print(f"{_v1.shape = }")
    print(f"{_v2.shape = }")
    print("_v1 is broadcasted to _v2 shape and added")
    print(f"{_v1+_v2 = }")

    return


@app.cell
def _(np):
    _v1 = np.array([1, 3, 2])
    _v2 = np.array([3, 3, 3])

    print(f"{_v1 = }")
    print(f"{_v2[:,None] = }")

    _v1 * _v2[:, None]


if __name__ == "__main__":
    app.run()
