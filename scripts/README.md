# `scripts`

| Script | Qué hace |
|---|---|
| [`build_xlsx.py`](build_xlsx.py) | Consolida todos los casos (`threats/`) y marcas (`brands/`) en un Excel con tres hojas: **Resumen**, **Casos** y **Marcas**. Lo corre el workflow [`release-xlsx.yml`](../.github/workflows/release-xlsx.yml) en cada tag `v*` y lo adjunta a la release como `condor-datos-<tag>.xlsx`. |

En local:

```sh
pip install pyyaml openpyxl
python scripts/build_xlsx.py condor-datos.xlsx
```

En el Excel las URLs van desactivadas (`hxxp`, `[.]`); la columna "Dominio a bloquear" va sin desactivar, para máquinas.
