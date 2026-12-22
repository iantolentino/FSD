# slugline

One function that turns a title into a URL slug. No dependencies, Python 3.10 or newer.

    from slugline import slugify
    slugify("Crème Brûlée, 2 ways")  # "creme-brulee-2-ways"

Letters that have no plain ASCII form (for example Chinese or Greek) are dropped. If nothing is left, it raises `ValueError`.

Run the tests with `python -m unittest`.
