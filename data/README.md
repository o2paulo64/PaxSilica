# Data (`data/`)

Structured datasets collected or produced during research.

## Folder Structure

- [`raw/`](raw/) — Original, immutable source files exactly as obtained. **Never edit files here directly.**
- [`processed/`](processed/) — Cleaned, normalized, or derived datasets generated from `raw/` via scripts in [`analysis/`](../analysis/).

## Documentation

For every dataset added, include either a companion `<dataset-name>.meta.md` file or an entry in [`sources/sources-index.csv`](../sources/sources-index.csv) noting:

- Origin / publisher and download date
- License and usage restrictions
- Column definitions (data dictionary) and units
- Any known gaps or caveats
