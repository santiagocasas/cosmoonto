# Sampler Chain Adapter Interface

This directory is reserved for future adapters that ingest actual sampler chain outputs
and populate `ingest/constraints.csv` automatically.

## Purpose

The main ingestion pipeline (`ingest/build_kg.py`) reads a flat CSV table. An adapter
reads a sampler's native output format, computes posterior summaries (mean ± 1σ), and
writes the matching rows to `constraints.csv` (or produces the TTL directly via the same
API as `build_kg.py`).

## Planned adapters

| Adapter file | Source format | Tool needed |
|---|---|---|
| `cobaya_adapter.py` | Cobaya `output/*.1.txt` + `params.yaml` | GetDist or manual |
| `montepython_adapter.py` | MontePython chains + `.paramnames` | GetDist |
| `topocobaya_adapter.py` | topocobaya verification output | topocobaya |

## Adapter interface contract

Each adapter must implement:

```python
def ingest(chain_dir: str | Path, output_csv: str | Path) -> None:
    """Read sampler output from chain_dir and append constraint rows to output_csv.

    Each row written must match the ingest/constraints.csv schema:
        experiment_id, experiment_label, reference,
        parameter_id, parameter_label,
        central, unc_plus, unc_minus, confidence_level,
        model_id, notes

    The function appends rows; it does not overwrite the file.
    """
```

## Notes

- GetDist (`pip install getdist`) can compute means and marginalised 1σ credible intervals
  from MontePython and Cobaya chains. Its `MCSamples.getLatex()` and
  `MCSamples.getMargeStats()` outputs are the natural source for `central`, `unc_plus`,
  `unc_minus`.
- topocobaya produces machine-readable verification reports that include parameter
  constraints; the adapter should parse those reports directly.
- The model_id must match an entry in `ingest/parameters.csv` / `kg/core.ttl`; adapters
  should take it as an explicit argument (not inferred from the chain).

## Status

No adapters are implemented yet. This directory documents the intended interface for
future implementation.
