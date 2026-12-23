# Site generator

Builds the English technical hub in `docs/` (served by GitHub Pages).

- `content.py`: page text, FAQ and figures. Edit here when a figure or fact changes.
- `build.py`: writes the HTML pages, JSON-LD, `llms.txt`, `robots.txt` and `sitemap.xml`. It also sets the update date (`UPDATED`).

```
python3 generator/build.py
```

Requires Python 3 only (standard library). Commit the regenerated `docs/` to publish.
