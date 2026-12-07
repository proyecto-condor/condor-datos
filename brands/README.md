# `brands/` · Marcas suplantadas

Un archivo por marca, entidad o programa que los delincuentes suplantan: `brands/<slug>.yaml` ([esquema](../schema/brand.schema.json)).

Para qué sirve:

- **Proteger a los legítimos.** `official_domains` es la lista de lo que **nunca** se bloquea. Es la primera defensa contra los falsos positivos.
- **Saber a quién avisar.** `security_contact` es el contacto de seguridad que la marca publica, si lo hay. Nunca se inventa ni se toma de fuentes no públicas.
- **Dar nombre estable a la marca.** El `slug` (kebab-case, ej. `acueducto-bogota`) es el mismo que usan `threats/` y `condor-backend`.

## Reglas

1. Un dominio oficial solo entra con una fuente pública (la marca, una autoridad o un medio que cita a la marca). Si no la hay, `official_domains: []`.
2. Una marca nueva se crea en el mismo PR que su primera amenaza.
3. Cambiar un `slug` es un cambio incompatible: se evita; si es inevitable, ADR.
