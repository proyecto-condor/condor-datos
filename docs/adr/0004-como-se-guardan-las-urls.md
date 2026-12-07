# 0004 · Cómo se guardan las URLs: crudas para máquinas, desactivadas para personas

- **Estado:** Propuesta
- **Fecha:** 2026-12-07

## Contexto

Un archivo con enlaces maliciosos activos se vuelve un riesgo: alguien hace clic, un cliente de chat los convierte en enlace o un escáner de correo los marca. Pero un bloqueador necesita el valor exacto.

## Decisión

Cada registro guarda ambos, derivados uno del otro:

- `indicator`: el dominio o la URL **cruda**, en minúsculas, sin comodines, en punycode si es internacionalizado. Es el único campo que usan las máquinas.
- `indicator_defanged`: el mismo valor desactivado (`hxxps://sitio[.]com/ruta`, puntos como `[.]`). Es el que se muestra a personas en README, issues, PRs y documentos.
- `domain`: el sitio a bloquear en DNS: el propio dominio o, si el indicador es una URL, su host (`https://mybank.toc.com.ec/login` → `mybank.toc.com.ec`). **Todo registro tiene uno**: sin un sitio concreto no hay registro. De aquí sale `exports/domains.txt`.
- `indicator_kind`: `domain` bloquea el dominio y sus subdominios; `url` solo esa ruta. Se prefiere `domain` cuando la fuente nombra un dominio, y `url` solo cuando la fuente muestra la ruta.
- Sin cadenas de consulta ni identificadores de víctimas: nunca se guardan datos personales.
- Se registra lo que la fuente escribe. Si la fuente lo da desactivado, se reactiva quitando `[.]` sin añadir ni cambiar nada más.
- En un dominio de una plataforma legítima (`vercel.app`, `replit.app`, `blogspot.com`) el indicador es el subdominio completo y se avisa en `notes`: jamás se bloquea la plataforma.

## Alternativas descartadas

- **Solo la versión desactivada:** obliga a cada consumidor a reactivarla y a tener su propia regla.
- **Solo la cruda:** inseguro para la lectura humana.
- **Hash del dominio:** los hashes son para las apps ([ADR 0005 de condor-apps](https://github.com/proyecto-condor/condor-apps/blob/main/docs/adr/0005-senales-anonimas.md)), pero la base abierta es pública y verificable.

## Consecuencias

- La validación debe comprobar que `indicator_defanged` coincide con `indicator` y que `domain` es el host de `indicator`.
- Los casos sin dominio o URL concreto no son registros: van a [`docs/casos-sin-dominio.md`](../casos-sin-dominio.md).
- Los archivos YAML contienen dominios maliciosos reales como texto: no los abras en un navegador ni los conviertas a enlaces.
