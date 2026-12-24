# Timeline (`timeline/`)

Chronological log of dated events, announcements, agreements, and milestones.

## Files

- [`events.csv`](events.csv) — Structured timeline table.

## Columns

| Column | Description |
| :--- | :--- |
| `date` | ISO date (`YYYY-MM-DD`, or `YYYY-MM` if exact day is unknown) |
| `title` | Concise headline of the event |
| `category` | High-level tag (e.g., `policy`, `agreement`, `infrastructure`, `statement`, `report`) |
| `actors` | Semicolon-separated entities involved |
| `location` | City, country, or `Global` |
| `source_id` | Matching key from [`sources/sources-index.csv`](../sources/sources-index.csv) |
| `summary` | Brief factual summary without speculation |
