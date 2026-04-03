# Context: AI approach documentation

## Purpose
- Summarize how AI tools were used to build the malaria learning repo.
- Capture verbatim prompts and workflow observations.

## Location
- Source: `ai_approach/ai_approach.tex`
- Output PDF: `ai_approach/ai_approach.pdf`

## Section list (in order)
1. Overview
2. Planning
3. Agents Used
4. Skills Created
5. Prompts by Component (longtable)
6. Style Instructions and Conventions
7. Observations

## Style conventions
- 11pt article class, 1-inch margins.
- Hyperlinks in MidnightBlue.
- Uses `longtable` for prompt capture and `itemize` for lists.
- Prompts are verbatim from conversation transcripts.

## Scope notes
- Focuses on workflow and prompts, not technical results.
- Mentions skills (`add-references`, `compile-tex-after-save`) and context files.

## Cross-references
- Root README links to `ai_approach/ai_approach.pdf`.
- `context_consistency.md` includes the AI approach files in the canonical tree.

## Compile command
- Run from `ai_approach/`:
  - `latexmk -pdf -interaction=nonstopmode -file-line-error "ai_approach.tex"`
