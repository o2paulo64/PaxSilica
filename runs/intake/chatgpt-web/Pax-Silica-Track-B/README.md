# Pax Silica · Philippine evidence file

Research cutoff and access date 2026-12-24, Asia/Manila. This is a public-record review and reproducible set of screening calculations. No external publication or private investor data is included.

## Read

Open report.md for the seven requested sections. In the separate HTML edition each source ID links to the inventory. The Markdown edition resolves IDs directly to external URLs. The inventory contains the precise locator and short extract. Original source PDFs remain at the issuing sites. The archive contains the index, not copies of third-party documents.

## Reproduce

Use Python 3.10 or newer with the standard library. Run the commands in this directory.

```sh
python3 -m unittest -v
python3 model.py
python3 model.py --it-mw 100 --utilization 0.85 --takeup 0.25
```

The default output matches results.json. The IT case is a separate illustrative load. It must not be added to the 3 GW planning case or to the 65–90 MLD range. The Singapore and APAC water numerators differ. A load fraction of 1 is a continuous draw. The rent case fixes price without escalation and is undiscounted.

For incremental NPV, copy comparison-template.json and fill in the discount rate as a fraction and both net cash-flow arrays, beginning with year zero. Run python3 model.py --comparison your-comparison.json. Use equal horizons with terminal values, the same price basis and separate runs for public cash and national value. A null amount raises an error. A zero requires evidence or an explicit scenario decision. No discount rate, tenant conversion probability or net benefit is supplied as fact.

## Join

- sources.csv and sources.json use id as the primary key. Year describes the document or baseline. Access dates reflect retrieval of public text, which may be indexed. Subsequent revisions, link changes and paywalls are possible.
- inputs.csv and inputs.json use input_id for each observation. Source links to sources.id. Use parameter with year and geography for series. Bounds and estimates remain qualified in caveats and unit. Missing numbers are null in JSON and empty in CSV, with status NOT FOUND. A linked record on a missing row is the closest evidence checked.
- claims.jsonl contains one claim per sourced paragraph or table row, with section path and source IDs. edges.csv maps claims and numeric observations to their records. An edge means cited evidence, not legal endorsement or proof of causation. Interpret whole paragraphs, including qualifications, together.
- model.py uses the tax brackets of A30 and exact unit conversions stated in the report. test_model.py checks internal consistency and boundary conditions. These checks do not certify a forecast.
- results.json is the default calculation output. seed-audit.csv preserves the individual lead dispositions. SHA256SUMS lists the other package files for integrity checks.

## Boundaries

Proposals, policy goals, reported statements and observed series have different uses. Direct official law and official publications take priority. Private disclosures establish what their issuers reported. Media, mirrored notices and reproductions are identified where material. This record provides a basis for public scrutiny. A parcel opinion requires certified instruments, consolidated law and local professional review. Do not publish personally identifying or sacred-site coordinates.
