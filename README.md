# DYZAV OpenBudget

**Follow public money. Verify public results. / Sigue el dinero público. Verifica los resultados.**

Open-source civic technology for fiscal transparency in Latin America. Our goal is to trace public resources from revenue and budget authorization to commitments, procurement, actual payments, delivery, quality and oversight, at the finest legally publishable and verifiable granularity. Missing links must be disclosed, not guessed. The project supports lawful information requests and proactive disclosure reforms.

**Status:** initial offline prototype using synthetic data. No official datasets integrated, production deployment, adoption or external contributions claimed. Alerts are not findings of corruption.

## Run / Ejecutar

Python 3.10+, standard library only:

```sh
python audit.py examples/synthetic.json
python -m unittest discover -s tests -v
```

The CLI validates the synthetic dataset envelope, rejects duplicate record IDs and JSON keys, and exits with status 2 on invalid input without emitting partial results. Missing amounts remain missing, not zero.

Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

See [research](docs/research.md), [methodology](docs/methodology.md), [transparency protocol](docs/transparency.md) and [roadmap](docs/roadmap.md).

## Español

Buscamos facilitar el control ciudadano del dinero público desde su origen hasta la entrega y calidad de los bienes y servicios. Cuando la información no esté disponible, documentaremos el vacío y facilitaremos solicitudes y propuestas normativas legítimas. El objetivo de trazabilidad centavo a centavo depende de los datos disponibles; nunca se inventarán operaciones ni vínculos. La versión inicial usa datos ficticios y no acredita adopción ni integración oficial.

Apache-2.0. Independent, nonpartisan, evidence-based. No confidential client code or personal data included.
