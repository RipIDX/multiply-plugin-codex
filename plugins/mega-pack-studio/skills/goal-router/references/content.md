# Content, documents and browser work

Use the supplied text or file directly when possible. A quote containing a product name remains text. Only visit a live page when the outcome requires it.

- `humanizer` Identify audience and meaning, replace generic claims with concrete language, preserve facts, names, timecodes and tone, then compare against the original. Return the revision.
- `markitdown` Convert a supplied document to Markdown. Retain headings, tables, links and reading order. Sample the beginning, middle and end against the source and flag OCR gaps.
- `context7-mcp` For a specific library API, determine the installed version, look up the matching official reference and check a minimal example against that version.
- `context7-auto-research` Compare documentation across versions only for migration or compatibility questions. Cite versioned sources and mark assumptions.
- `page-analysis` Inspect the named page at relevant widths, identify the affected element, and report a reproducible issue with its impact.
- `accessibility-audit` Test keyboard navigation, focus visibility, labels, contrast and zoom. Separate observed failures from checks requiring assistive technology.
- `e2e-testing` Exercise the requested path with test data, asserting state after each action. Avoid irreversible production submissions.
- `deep-research` Define the question and required date range. Compare independent sources, link evidence and surface important disagreements.
- `web-scraping` Extract the requested fields from permitted pages. Validate one example, handle missing values and deduplicate rows. Respect access limits.
- `file-download` Check the source, requested type and destination. Verify the resulting file can be opened without executing it.
- `form-filling` Map provided values to labeled fields, flag omissions and stop before submission unless authorized.
- `setup` Diagnose a requested browser setup problem. Check the existing installation and present the smallest appropriate repair before changing configuration.
