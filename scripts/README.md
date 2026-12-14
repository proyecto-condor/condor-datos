# `scripts`

| Script | What it does |
|---|---|
| [`build_xlsx.py`](build_xlsx.py) | Consolidates the cases and brands **of one country** into an Excel workbook with three sheets: **Resumen**, **Casos** and **Marcas**. The [`release-xlsx.yml`](../.github/workflows/release-xlsx.yml) workflow runs it on every `v*` tag for each folder in `threats/` and attaches `condor-datos-<country>.xlsx` to the release. |

Locally:

```sh
pip install pyyaml openpyxl
python scripts/build_xlsx.py co condor-datos-co.xlsx
```

In the Excel, URLs are defanged (`hxxp`, `[.]`); the "Dominio a bloquear" column is not defanged, for machines.
