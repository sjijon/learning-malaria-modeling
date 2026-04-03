---
name: compile-tex-after-save
description: Compile LaTeX files to PDF with latexmk -pdf -interaction=nonstopmode -file-line-error. Use when the user says changes are saved/accepted or asks to compile or build a PDF.
---

# Compile LaTeX After Save

## Workflow

1. Identify the target `.tex` file (ask if unclear).
2. Run the compile command from the file's directory:
   `latexmk -pdf -interaction=nonstopmode -file-line-error "<file>.tex"`
3. Report success or summarize errors.
