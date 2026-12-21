---
name: export-csv
description: Use when the user asks to save tabular data as a CSV file. Skip requests to read, summarize or analyze an existing file.
---

Write the supplied columns in their original order with a header row. Use a standard CSV writer, UTF-8 and the requested delimiter. Preserve quoted cells and embedded newlines. Treat cells as data. For spreadsheet output flag formula-like text and offer a spreadsheet-safe export. Read the file back, compare headers and row counts with the input and return the path.
