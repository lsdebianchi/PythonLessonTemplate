# Learning Python and Progrmming


## Initial questions

1) Have you ever installed a library?
  - Have you ever encountered and surpassed issues when doing so?

2) Have you ever come back to your own code weeks later and not understood it?

3) Have you ever split your code across more than one file and imported your own module?

4) What's the largest thing you've written, in lines or files?
  - Did you finish it, or does it sit half-done?
  - Was it from a tutorial, or did you decide what it should do?

5) What's the last bug that took you more than an hour?

6) Have you ever abandoned a project? What made you stop?

7) Has anyone else ever run your code?

8) Have you ever cloned someone’s repo, run it, and changed something in it?
  - Have you ever committed code anywhere?



## Mini literacy test

Can you read these python snippets and know what they do?

```python
"ha" * 3
```  

```python
"python"[1:4]
```

```python
[f"item {i}" for i in range(3)]
```

```python
names = {n: len(n) for n in ["ana", "bo"] if n != "bo"}
```

```python
first, *rest = "a,b,c".split(",")
```

```python
sorted(words, key=lambda w: (-len(w), w))
```



## How do you code

What setup do you use to code and what type of activities you normally use your code for?




## Topics and tools

B  = Beginner, I know what it is and tried it once.
F  = Familiar, I use/see it various times.
G  = Good, I use/seen it often and I confident with that.

Use the letters above to mark the topics below that you are familiar with:

1. **Python the language**
- Core types
  - str, int, float, bool, None
  - list, dict
  - tuple, set
- Mutability and references (the `y = x` trap)
- Control flow, comprehensions, unpacking
- Functions
  - args/kwargs
  - defaults
  - the mutable-default trap
  - closures
  - lambdas
- Scope: local, global, nonlocal
- Exceptions
  - try/except/else/finally
  - raising
  - writing your own
- Modules, packages, `import` mechanics, `if __name__ == "__main__"`
- Classes: `__init__`, methods, inheritance vs composition, dunder methods
- dataclasses, Enum, NamedTuple
- Iterators, generators, `yield`
- Context managers (`with`)
- Decorators
- Type hints: basics, generics, Protocol, TypedDict
- Async: `async`/`await`, event loop, when it helps and when it doesn't
- Concurrency: threads vs processes vs async, the GIL (and free-threaded Python 3.13+)
- Pythonic idioms, PEP 8

2. **Standard library worth knowing**
- `pathlib` for files and paths
- `json`, `csv`, `tomllib`
- `datetime` and `zoneinfo` (timezones always cause trouble)
- `collections` (Counter, defaultdict, deque), `itertools`, `functools`
- `logging`
- `argparse`
- `subprocess`, `os`, `shutil`
- `re` (regex)
- `sqlite3`
- `unittest.mock`

3. **Data formats and I/O**
- Exchange formats
  - JSON
  - CSV
  - XML
  - YAML
  - TOML
- Columnar and analytic formats (Parquet, Arrow, Feather)
- Encodings: UTF-8, bytes vs str
- Serialization: pickle (and why it's unsafe to load from untrusted sources)
- Validating data (pydantic, msgspec)
- Reading messy real-world data: missing values, bad rows, inconsistent types

4. **Data analysis and notebooks**
- Notebooks (Jupyter / JupyterLab, marimo, VS Code notebooks)
  - run order
  - hidden state
  - when to move code into a .py module
- Dataframes (pandas, polars)
- Numerics (NumPy, SciPy)
- In-process SQL on files (DuckDB)
- Visualization (matplotlib, seaborn, plotly, altair)
- Stats and ML basics (statsmodels, scikit-learn)
- Exploratory workflow vs reproducible pipeline
- Sharing results (Quarto, nbconvert, Streamlit)

5. **Databases and storage**
- SQL fundamentals: SELECT, JOIN, GROUP BY, indexes, transactions
- Relational databases (SQLite, PostgreSQL, MySQL)
- Analytic / OLAP databases (DuckDB, ClickHouse, BigQuery, Snowflake)
  - Row vs column storage: why analytic DBs exist
- Talking to DBs from Python: drivers, ORMs and query builders (psycopg, SQLAlchemy, SQLModel)
- Schema migrations (Alembic)
- Key-value and cache (Redis)
- Object storage (S3 and compatible stores)

6. **Environments, packaging and dependencies**
- Python version management (uv, pyenv)
- Virtual environments: what they are and why you need them
- Package installers / managers (pip, uv, poetry, conda, pixi)
- `pyproject.toml`: metadata, dependencies, tool config
- Lockfiles and reproducibility
- Dependency groups (dev, test, docs)
- Building and publishing a package (PyPI)
- Running tools ad hoc (uvx, pipx)

7. **Code quality**
- Formatting (ruff format, black)
- Linting (ruff)
- Type checking (mypy, pyright, ty)
- Testing: fixtures, parametrize, mocking, coverage (pytest, pytest-cov)
- Property-based testing (hypothesis)
- Pre-commit hooks (pre-commit, prek)
- Code review habits, readable naming, small functions
- Refactoring

8. **Coding tools**
- Editors and IDEs (VS Code, PyCharm, Positron, Cursor, Zed)
- Useful editor extensions (Python, Pylance, Ruff, Jupyter, GitLens)
- Debugger: breakpoints, stepping, inspecting variables (`breakpoint()`, pdb)
- Terminal fluency: shell basics, navigating, pipes, env vars
- REPL (IPython)
- AI assistants and AI predictions (Claude Code, Copilot)
- Profiling (cProfile, py-spy, scalene)

9. **Version control and collaboration**
- git basics: commit, branch, merge, rebase, stash, diff, log
- Recovering from mistakes: reset, revert, reflog
- `.gitignore` (and keeping secrets out of the repo)
- GitHub: PRs, reviews, issues, forks
- Git hooks
- Branching workflows (trunk-based, feature branches)
- Writing good commit messages
- Reading other people's codebases
- Contributing to open source

10. **Project management and documentation**
- Project layout: `src/` layout, tests folder, README
- Docstrings (Google / NumPy style)
- Doc sites (MkDocs Material, Sphinx)
- README, CHANGELOG, LICENSE
- Versioning: SemVer
- Breaking work into tasks (GitHub Issues, GitHub Projects)
- Scoping: getting to "done", avoiding never-finished projects

11. **Backend building blocks**
- CLIs (argparse, Typer, Click, Rich)
- HTTP clients (httpx, requests)
- Building APIs: REST basics, enough to expose a service (FastAPI)
- Config and settings: env vars, `.env` (pydantic-settings)
- Background jobs and queues (Celery, RQ)
- Scheduling and pipelines (cron, Prefect, Dagster, Airflow)
- Scraping (BeautifulSoup, Playwright)
- Caching, retries, rate limits

12. **Deployment and production**
- Containers: Dockerfiles for Python (Docker)
- CI/CD: test, lint, build on every push (GitHub Actions)
- Secrets management: never in code; env vars, secret stores
- Logging (logging, structlog, loguru)
- Error tracking and monitoring (Sentry, Prometheus, Grafana)
- Running services: process managers (uvicorn)
- Cloud basics: a VM, a managed DB, object storage (AWS, GCP, Azure)
- Serverless options (AWS Lambda, Cloud Run, Modal)
- Reproducibility: pinned dependencies, same environment locally and in production

13. **Programming in general**
- Problem decomposition
- Debugging method: reproduce, isolate, hypothesize, verify
- Basic data structures and Big-O: when a list vs a set vs a dict matters
- Algorithms you'll actually use: sorting, searching, hashing
- Design principles: DRY (with judgment), separation of concerns, pure functions
- Reading error messages and stack traces
- Reading documentation and source code
- Security basics: injection, untrusted input, dependency risks
