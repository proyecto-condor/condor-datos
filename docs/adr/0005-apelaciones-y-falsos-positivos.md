# 0005 · Apelaciones y falsos positivos

- **Estado:** Propuesta
- **Fecha:** 2026-12-07

## Contexto

Bloquear a un negocio legítimo es el peor error posible. La base es pública y la usan terceros: un falso positivo debe corregirse rápido y de forma visible.

## Decisión

- **Cómo se apela:** cualquier persona abre un issue con la plantilla `Falso positivo` (etiqueta `falso-positivo`) con el dominio, quién es el dueño y cómo comprobarlo. También se acepta la vía del formulario del backend cuando exista (`app/threats/(appeals)`).
- **Prioridad:** tiene prioridad sobre cualquier otro trabajo. Meta: primera respuesta en 72 horas.
- **Cómo se resuelve:** se contrasta con `brands/` (dominios oficiales), con la fuente original y con el registro del dominio. Si era legítimo: `status: false_positive`, más el bloque `appeal` con el enlace al issue y la resolución. Si se mantiene, se responde con la evidencia.
- **Qué pasa con el registro:** no se borra. Queda como `false_positive` para trazabilidad y **sale de las listas de bloqueo en el mismo exporte**.
- **Prevención:** un dominio de `official_domains` jamás puede ser un `indicator` (ni sus subdominios), y las plataformas compartidas se registran por subdominio ([ADR 0004](0004-como-se-guardan-las-urls.md)). La validación de CI lo comprueba.
- **Quién resuelve:** un aprobador (`CODEOWNERS`) distinto de quien creó el registro.

## Alternativas descartadas

- **Borrar el registro:** pierde el historial y deja a los consumidores sin saber que hubo un error.
- **Apelar por correo privado:** no deja rastro público ni obliga a un plazo.

## Consecuencias

- Los consumidores deben tratar `false_positive` como "quitar de la lista" en cuanto lo vean.
- Se necesita medir el tiempo de respuesta y publicarlo cuando haya volumen.
