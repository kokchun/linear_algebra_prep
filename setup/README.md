# Setup

In this course we'll work a lot with numpy for numerical linear algebra
and then visualize the concepts using matplotlib and manim. We'll also
use marimo notebooks throughout this course as a modern replacement for
jupyter notebook.


## Virtual environment and tools

Start with initializing uv and then installing necessary tools for marimo

```bash
uv init --no-package --python 3.13
uv add marimo nbformat ipykernel numpy matplotlib manim
```

To create and run a marimo notebook

```bash
uv run marimo edit notebook_name.py --watch
```


## gitignore

Very important to add media to your gitignore as manim videos will be very large.

## Install ruff and pre-commit

Ruff is a formatter and linter for python and pre-commit can make it run before each commmit - making the code look nice and uniform.

```bash
uv tool install ruff
uv tool install pre-commit
```

To run it manually

```bash
uv run ruff check . --fix
uv run ruff format .
```

Now add it to pre-commit by creating a file in the root called `.pre-commit-config.yaml` and add the same content as the file in this repo.

Install the pre-commit hook

```bash
uv run pre-commit install
```

To run pre-commit on all files

```bash
uv run pre-commit --all-files
```

## LaTeX

Manim uses LaTeX to render numbers and formulas. So install it

```bash
# mac
brew install --cask mactex-no-gui

# windows
winget install MiKTeX.MiKTeX
```
