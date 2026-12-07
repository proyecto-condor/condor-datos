# 0006 · Fuentes, estados y fechas de un registro

- **Estado:** Propuesta
- **Fecha:** 2026-12-07

## Contexto

El primer lote nace de fuentes públicas (alertas oficiales, CSIRT, prensa, investigación de proveedores de seguridad y bases comunitarias), no de nuestro analizador. Hay que dejar claro cuánto respaldo tiene cada registro.

## Decisión

- **Fuente obligatoria:** `sources` tiene al menos una entrada que se leyó de verdad, con `url`, `publisher`, `date` y `kind`.
- **Tipos de fuente (`kind`):** `news`, `official_alert`, `csirt`, `community_db` y `vendor_research` (informe técnico de un proveedor de seguridad con indicadores). Este último se agrega a los cuatro previstos en la SPEC porque es lo más común y no es prensa ni una alerta oficial.
- **Estados:**
  - `reported`: una fuente pública lo señala. Es el valor por defecto.
  - `confirmed`: lo confirma una fuente oficial (la marca suplantada, un CSIRT o una autoridad) o lo verificamos con evidencia propia.
  - `down`: dejó de responder.
  - `false_positive`: era legítimo ([ADR 0005](0005-apelaciones-y-falsos-positivos.md)).
- **`first_seen`:** la fecha más antigua que conocemos de una fuente pública. Si la fuente solo da su fecha de publicación, esa es. No es la fecha de registro del dominio.
- **`verification`:** dice quién verificó y cómo ("alerta oficial del CSIRT", "veredicto automático de urlquery", "lectura de la nota; no se visitó el sitio"). Nunca se afirma una verificación que no ocurrió.
- **`reported_at`:** la fecha de publicación de la fuente principal (`sources[0]`). Así se ven las dos: cuándo apareció el sitio (`first_seen`) y cuándo se publicó (`reported_at`).
- **Datos de contexto de cada caso:** `brand_name` (empresa suplantada) y `sector`; `channel` (`sms`, `whatsapp`, `email`, `social_media`, `search_ads`, `web`, `unknown`); `lure` (el gancho en una línea); `data_targeted` (`credentials`, `card`, `otp`, `personal_id`, `bank_data`, `bank_transfer`, `app_install`); `infrastructure` (`ip`, `hosting`, `registrar`, `tld`, `created_at`, solo si una fuente lo afirma); `campaign` y `actor` (solo si una fuente los nombra).
- **Regla de oro de los datos de contexto:** si la fuente no lo dice, el campo es `null` (o `unknown` en `channel`) y la duda se explica en `notes`. Nunca se deduce de un nombre de dominio ni se completa de memoria. Lo único calculado es `tld`, que sale del propio dominio.
- **Fuera de alcance:** una fuente sin dominio concreto no genera registro; va a `docs/casos-sin-dominio.md`.

## Alternativas descartadas

- **Marcar todo como `confirmed`:** da una falsa sensación de certeza a quien bloquea.
- **Exigir dos fuentes:** deja fuera casos reales que solo documenta una alerta oficial.

## Consecuencias

- Quien consuma la base decide qué estados bloquea (recomendado: `confirmed` siempre; `reported` si acepta el riesgo).
- Los estados `down` y `false_positive` se actualizan con el tiempo; las fechas de las fuentes pueden quedar viejas. Un registro viejo no implica que siga activo.
