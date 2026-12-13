# Contributing / Cómo contribuir

DYZAV OpenBudget welcomes evidence-based contributions to public fiscal transparency. The current version is an offline synthetic-data prototype, not an operational public audit service.

## Getting started / Primeros pasos

1. Fork the repository and create a focused branch.
2. Use Python 3.10+ and run `python -m unittest discover -s tests -v`.
3. Reproduce issues with synthetic fixtures; explain expected and actual behavior.
4. Open a pull request describing the change, tests, limitations and any relevant public sources.

Contributions in English or Spanish are welcome. Consult the [methodology](docs/methodology.md) and [roadmap](docs/roadmap.md) before proposing new screening rules.

## Evidence and privacy / Evidencia y privacidad

- Never include credentials, private client code, personal data or unauthorized records.
- Distinguish missing values from zero, and keep currencies, accounting periods and scopes comparable.
- Do not characterize screening alerts as proof of corruption.
- For proposed public datasets, document publisher, official URL, reuse terms, coverage and identifiers before ingestion. Do not introduce real datasets into the current synthetic-only execution path.
- Add tests for new behavior and preserve existing tests. Report limitations openly.

Contributions must be compatible with the project's Apache-2.0 license. Be respectful, nonpartisan and open to corrections.
