# `scripts`

| Script | Qué hace |
|---|---|
| [`build_xlsx.py`](build_xlsx.py) | Consolida los casos y marcas **de un país** en un Excel con tres hojas: **Resumen**, **Casos** y **Marcas**. El workflow [`release-xlsx.yml`](../.github/workflows/release-xlsx.yml) lo corre en cada tag `v*` para cada carpeta de `threats/` y adjunta `condor-datos-<país>.xlsx` a la release. |

En local:

```sh
pip install pyyaml openpyxl
python scripts/build_xlsx.py co condor-datos-co.xlsx
```

En el Excel las URLs van desactivadas (`hxxp`, `[.]`); la columna "Dominio a bloquear" va sin desactivar, para máquinas.
