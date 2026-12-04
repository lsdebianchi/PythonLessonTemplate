

## Lesson setup

a) Share screen
b) VS code live session
  - get live share extension
  - use github account to sign in
  - launch a session (and send the invite link to the other person)


## What is a language

1. Run some python code
  a) terminal
  b) python extension in VS code
  c) jupiter like python files (do later)
    - add `ms-python.python` vs code extension
    - add `ms-toolsai.jupyter` vs code extension

2.  Look at the MiniLang example


## Setup python

Install Homebrew
```sh
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Install UV
```sh
brew install uv
```

(fun packages/things to try: cowsay, cmatrix, tree, btop, fastfetch, brew uninstal, brew list)

Install a python with uv
```sh
uv python install
```

Install Ruff
```sh
brew install ruff
```

Install Ruff
```sh
brew install ruff
```

(or if one wants to skip homwbrew)
  `curl -LsSf https://astral.sh/uv/install.sh | sh` for direct UV download
  `uv tool install ruff` for ruff from uv


Now you can run python files with uv:
  `uv run myfile.py`

And use ruff:
  `ruff check .`
  `ruff format .`
  
  (or via vs code extension: `charliermarsh.ruff`)
  (vs code settings:)
  ```json
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
      "source.fixAll": "explicit",
      "source.organizeImports": "explicit"
    }
  }
  ```

## Lesson 1

Variables, boolean, math, conversion, and print.

## Lesson 2

String manipulation, and making your first tool.

Initialy by `input`, then by input file.

## Trivia, how fast is python?

## Lesson 3

Add vs code extension `tommyguo.turtle-viewer`
Write simple turtle programs.

```python
import turtle

turtle.forward(100)
```

## Terminal

Basic commands:
pwd, ls, ls -la, cd, .. ~ -
mkdir, touch, cp, mv, rm, rm -r
cat, head, tail
open, code, clear

## Git + Github

vs code integrated tools

Baisc commands
init, clone, status
add, add ., commit -m "mess"
branch, branch -M main, switch -c [name]
remote add origin [url]
push, push -u origin [main]
pull
fetch

.gitignore
