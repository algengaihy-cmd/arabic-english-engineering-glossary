# Contributing

Thanks for helping improve this project.

## Adding or correcting terms

- Keep `data/glossary.csv` and `data/glossary.json` in sync: same terms, same fields.
- Use standard engineering usage; note the discipline in the `category` field.
- Arabic translations should use clear Modern Standard Arabic technical terms.

## Code changes

- Run the tests before opening a pull request: `PYTHONPATH=. pytest -q`
- Keep the search API dependency-free (standard library only).

## Pull requests

Describe what changed and why. Small, focused changes are easiest to review.
