# Spec 0001 · `condor-datos` · Primer alcance

> **Estado:** borrador · **Arquitectura:** [architecture.md](../architecture.md) · **Contrato con el backend:** SPEC §8.3 y `app/open-data` de [`condor-backend`](https://github.com/proyecto-condor/condor-backend)

## 1. Objetivo

Un catálogo público, abierto y verificable de sitios de phishing y malware que atacan a personas en Colombia y Ecuador, que cualquier proveedor de internet, banco o investigador pueda descargar y usar sin pedir permiso, y que cada persona pueda revisar y corregir.

## 2. Fuera de alcance

Datos personales de víctimas, binarios de malware, capturas sin permiso de su fuente, reputación de personas, spam o fraudes sin dominio concreto, otros países (por ahora), y cualquier contenido que no sea phishing o malware.

## 3. Requisitos

| ID | Requisito |
|---|---|
| DA-1 | Un archivo YAML por amenaza en `threats/<país>/<marca>/<id>.yaml`. |
| DA-2 | Campos mínimos: `id` (`cnd-AAAA-NNNNNN`), `indicator`, `indicator_defanged`, `indicator_kind`, `domain` (el host a bloquear), `brand_name`, `sector`, `reported_at`, `channel`, `lure`, `data_targeted`, `infrastructure`, `campaign`, `actor` (con `null` cuando la fuente no lo dice), `type` (`phishing`/`malware`), `brand`, `country` (`CO`/`EC`), `status` (`reported`/`confirmed`/`down`/`false_positive`), `first_seen`, `sources[]`, `evidence`, `verification`, `notes`. |
| DA-3 | Todo registro nombra un sitio concreto (dominio o URL); sin él va a `casos-sin-dominio.md`. Cada registro cita al menos una fuente pública realmente leída; ningún dominio, fecha o fuente se inventa. |
| DA-4 | Un archivo `brands/<slug>.yaml` por marca, con dominios oficiales (solo con fuente pública), sector, país y contacto de seguridad público. |
| DA-5 | JSON Schema para cada tipo de registro en `schema/`. |
| DA-6 | Validación en CI: esquema, `indicator_defanged` coherente, la marca existe, ruta coherente con país y marca, `id` único, ningún dominio oficial como amenaza. |
| DA-7 | Exportes diarios `threats.json`, `threats.csv` y `domains.txt` en `exports/`, generados por el backend. El lote inicial de `domains.txt` y `threats.json` se construyó desde los YAML. |
| DA-8 | Un falso positivo sale de `domains.txt` en el mismo exporte en que se resuelve; el registro se conserva. |
| DA-9 | Nunca se suben binarios de malware, solo `sha256`. Las capturas solo si vienen de la fuente. |
| DA-10 | Plantillas de issue para reportar un caso y para apelar un falso positivo. |
| DA-11 | `threats/INDEX.md` lista cada caso con su sitio desactivado, marca, país, tipo, estado, fecha y fuente. |

## 4. Criterios de aceptación

- Un PR que añade un caso válido se aprueba en menos de 15 minutos de lectura.
- Un archivo inválido falla en CI con un mensaje que dice qué campo y por qué.
- Ningún dominio de `official_domains` aparece en `domains.txt`.
- Una apelación recibe primera respuesta en 72 horas.

## 5. Hitos

1. **Lote inicial (hecho en este PR):** esquemas, carpetas, ADRs y un primer lote de casos de fuentes públicas de Colombia y Ecuador.
2. **Validación en CI** (DA-6) y plantillas de issue (DA-10).
3. **Primer exporte generado por el backend** (DA-7) y decisión sobre permisos de escritura ([architecture.md](../architecture.md), pregunta 1).
4. **Apelaciones con SLA medido** (DA-8) y contactos de seguridad de las marcas.
5. **Aliados:** un proveedor de internet o un banco que consuma `exports/`.

## 6. Preguntas abiertas

- Fuente de verdad compartida con el backend y rangos de `id` ([architecture.md](../architecture.md), preguntas 2 y 3).
- ¿Se publica una lista `domains.txt` separada solo con `confirmed`?
- ¿Cuándo pasa un caso de `reported` a `down`? ¿Quién lo revisa y con qué frecuencia?
- ¿Se agrega Perú u otros países? El esquema fija `CO` y `EC`.
