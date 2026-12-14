# Arabic–English Engineering Glossary

A bilingual glossary of 189 civil, water and coastal engineering terms (English ↔ Arabic), collected from professional engineering practice and standard usage. Useful for translation, report writing and technical communication.

## Usage

```python
from glossary import search, translate
print(translate("groundwater"))      # المياه الجوفية
print(search("dam"))                  # matching entries
```

Data: `data/glossary.csv` and `data/glossary.json`. Contributions of new terms are welcome via pull request.

## License
MIT

## Why this exists

Engineering reports, drawings and research in the region often move between Arabic and English. Inconsistent terminology — especially in coastal, groundwater and irrigation work — creates real ambiguity in specifications and academic writing. This glossary records the terms as used in professional practice so translations stay consistent across documents.

## Data formats

- `data/glossary.csv` — spreadsheet-friendly, one term per row.
- `data/glossary.json` — the same 189 terms for programmatic use.

## Example

```bash
python examples/search_terms.py
```

## Testing

```bash
PYTHONPATH=. pytest -q
```

CI runs the tests on Python 3.10–3.12. See [CONTRIBUTING.md](CONTRIBUTING.md) to add or correct terms.
