---
name: add-references
description: Look up academic references online, fetch DOI metadata via WebSearch and WebFetch, and append complete BibTeX entries to references.bib. Use when the user asks to add a reference, cite a paper, find a DOI, or build a .bib file.
---

# Add References

## Workflow

1. Collect what the user has: title, authors, year, venue, DOI, URL.
2. Use `WebSearch` to find the DOI or official landing page.
3. Use `WebFetch` to pull metadata, preferring Crossref:
   - `https://api.crossref.org/works/<doi>`
   - If Crossref fails, fetch `https://doi.org/<doi>` and parse fields from the page.
4. Build a complete BibTeX entry using the metadata. Do not guess missing fields.
5. Pick a citation key: `firstauthorYYYYshorttitle` (lowercase, strip punctuation).
6. Append the entry to `references.bib` at the repo root (create file if missing).
7. Report the key and DOI back to the user.

## BibTeX template

```bibtex
@article{firstauthorYYYYshorttitle,
  author = {Last, First and Last, First},
  title = {Title},
  journal = {Journal},
  year = {YYYY},
  volume = {V},
  number = {N},
  pages = {PP--PP},
  doi = {10.xxxx/xxxxxx},
  url = {https://doi.org/10.xxxx/xxxxxx}
}
```

## Notes

- If multiple papers match, ask the user which one to add.
- If the key already exists, append a suffix like `a`, `b`.
