# OpenDrug

Open-source AI drug discovery pipeline for neglected diseases — RDKit, GNN pre-screening, public domain results.

## Phase 1

Targets WHO neglected tropical diseases (NTDs). Implements:
- Target library (top 10 NTD targets)
- Compound filtering (Lipinski Ro5)
- Property prediction (AttentiveFP stub)
- Docking engine (synthetic scoring)
- Results publisher (DuckDB)
- CLI: `opendrug screen --target trypanosoma_rel1 --n-compounds 100`

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```bash
opendrug screen --target trypanosoma_rel1 --n-compounds 100
```

## License

MIT
