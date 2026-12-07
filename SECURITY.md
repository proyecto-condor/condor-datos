# Política de seguridad

Cóndor protege a personas que no saben de ciberseguridad. Una falla nuestra no solo nos afecta a nosotros: puede dejar expuesta a la gente que confía en la app. Por eso tomamos en serio cada reporte.

## 🔐 Cómo reportar una vulnerabilidad

**No abras un issue público, ni lo comentes en un PR o en redes.**

Repórtala en privado desde GitHub:

👉 **[Reportar una vulnerabilidad](https://github.com/proyecto-condor/condor-datos/security/advisories/new)**
(pestaña **Security** → **Report a vulnerability**)

Incluye, si puedes:

- Qué está afectado (esquemas, validación, exportes, flujo de publicación, un registro concreto).
- Pasos para reproducirla y el impacto que imaginas.
- Versión, commit o fecha en que la viste.
- Una prueba de concepto mínima. **Sin malware real**: usa hashes `SHA-256` y URLs desactivadas (`hxxps://ejemplo[.]com`).

## ⏱️ Qué puedes esperar

| Etapa | Plazo |
|---|---|
| Confirmamos que recibimos tu reporte | 72 horas |
| Evaluación inicial y severidad | 7 días |
| Corrección de fallas críticas | Lo antes posible, máximo 30 días |
| Divulgación pública coordinada | Hasta 90 días, acordada contigo |

Trabajamos en nuestro tiempo libre: si algo se demora, te lo diremos. Te mantendremos al tanto en el mismo reporte.

## 🎯 Lo que más nos importa

Por la naturaleza del proyecto, estas fallas son de **máxima prioridad**:

- **Envenenamiento de la lista**: lograr que la base incluya sitios legítimos (un dominio oficial de una marca, una plataforma completa) o deje de incluir sitios maliciosos.
- **Alteración de los exportes**: que `exports/` publique algo distinto a lo que dicen `threats/` y `brands/`, o que alguien la modifique sin revisión.
- **Fuga de datos personales**: cualquier dato de una víctima, un correo, un número o un identificador dentro de un registro, una evidencia o el historial.
- **Malware o enlaces activos**: un binario, una captura con datos o una URL sin desactivar donde no corresponde.
- **Abuso del flujo de apelaciones o de reportes**: usar la base para dañar a un negocio legítimo.
- **Compromiso de la infraestructura**: permisos de escritura, CI, llaves o credenciales.

## ✅ Investigación de buena fe

Si investigas de buena fe y sigues esta política, no tomaremos acciones en tu contra y te agradeceremos públicamente (si quieres). A cambio te pedimos:

- No acceder, modificar ni borrar datos de otras personas.
- No hacer ataques de denegación de servicio ni pruebas que degraden el servicio.
- No usar ingeniería social contra el equipo, aliados o usuarios.
- Probar solo contra tus propias cuentas, dispositivos o un entorno local.
- Darnos un tiempo razonable para corregir antes de publicar.

## ℹ️ Esto no es una vulnerabilidad de Cóndor

| Caso | Dónde va |
|---|---|
| Encontraste un **sitio de phishing** o una **descarga maliciosa** | [Issue público](https://github.com/proyecto-condor/condor-datos/issues/new?template=nuevo-caso.yml) con la URL desactivada |
| Un **sitio legítimo** quedó en la base | Issue con la plantilla `Falso positivo` (etiqueta `falso-positivo`) |
| Te **estafaron** | Denuncia ante la autoridad de tu país (en Colombia, la Fiscalía o el CAI Virtual de la Policía) y contacta a tu banco de inmediato |

## 🏅 Reconocimiento

No tenemos programa de recompensas en dinero: nadie gana dinero con este proyecto. Sí reconocemos a quienes reportan de forma responsable en las notas de la versión que corrige la falla.

## 📦 Versiones soportadas

Este repositorio no tiene versiones: solo se da soporte a la rama `main` y a los exportes que se generan desde ella.
