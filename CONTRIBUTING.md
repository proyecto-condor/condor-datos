# Reglas del proyecto

Gracias por sumarte a **Proyecto Cóndor**. Esta base de datos la usarán proveedores de internet, bancos y apps para bloquear sitios: un error nuestro puede dejar a alguien sin acceso a su banco o sin protección. Estas reglas existen para merecer esa confianza.

> Si una regla te estorba o no tiene sentido, abre un issue y discutámosla. Lo que no se vale es saltársela.

---

## 🧭 Las reglas de oro

1. **Cada dato tiene fuente pública.** Un registro sin al menos una fuente que alguien pueda abrir y leer no entra.
2. **No inventes nada.** Ni dominios, ni fechas, ni marcas, ni fuentes. Si la fuente no dice algo, el campo es `null` y la duda va en `notes`. Si no hay un sitio concreto, el caso va a [`docs/casos-sin-dominio.md`](docs/casos-sin-dominio.md), no a `threats/`.
3. **Un falso positivo es el peor error.** Los dominios oficiales de una marca nunca se bloquean. Las apelaciones se atienden primero que todo lo demás ([ADR 0005](docs/adr/0005-apelaciones-y-falsos-positivos.md)).
4. **Cero datos personales.** Ni de víctimas ni de nadie: ni correos, ni números, ni cadenas de consulta con identificadores.
5. **Foco: phishing y malware.** Nada de desinformación, spam ni "ya que estamos".

---

## 🧪 Reglas de los datos

- **Desactiva las URLs** en issues, PRs y documentos: `hxxps://pagos-acueducto-bogota[.]com/login`. En el YAML, `indicator` y `domain` van sin desactivar (son para máquinas) e `indicator_defanged` desactivado ([ADR 0004](docs/adr/0004-como-se-guardan-las-urls.md)).
- **No visites el sitio malicioso** para documentarlo. Documenta a partir de las fuentes.
- **Nunca subas malware**, ni como archivo ni como adjunto. Solo su hash `SHA-256`.
- **Capturas de pantalla**: solo si vienen de la fuente y su licencia lo permite.
- **Un archivo por amenaza** en `threats/<país>/<marca>/<id>.yaml`, validado contra [`schema/`](schema/) ([ADR 0001](docs/adr/0001-yaml-como-formato-fuente.md), [ADR 0002](docs/adr/0002-estructura-de-carpetas.md)).
- **Estado honesto**: `reported` si una fuente pública lo señala; `confirmed` solo con confirmación oficial (la marca, un CSIRT o una autoridad) o evidencia propia. El campo `verification` dice quién verificó y cómo, y nunca afirma algo que no ocurrió ([ADR 0006](docs/adr/0006-fuentes-estados-y-fechas.md)).
- **Marca**: si la marca no existe en `brands/`, créala en el mismo PR. Un dominio oficial solo se agrega con una fuente pública.
- **Plataformas compartidas** (`vercel.app`, `duckdns.org`, `blogspot.com`…): el indicador es el subdominio completo. Nunca la plataforma.
- **No modifiques `exports/` a mano**: lo genera el job de `condor-backend`. Tampoco `threats/INDEX.md`.
- **Si un caso resulta legítimo**, no lo borres: cámbialo a `false_positive` con el bloque `appeal`.

---

## 🛠️ Cómo trabajamos

### 1. Todo empieza en un issue

- Antes de cambiar algo grande (esquema, estructura, reglas), **busca o abre un issue** y pide que te lo asignen.
- Para un caso nuevo basta el issue con la plantilla [Reportar un sitio](../../issues/new?template=nuevo-caso.yml), o un PR directo con un archivo.
- Si llevas más de una semana sin avance, comenta: liberar una tarea también es ayudar.

### 2. Ramas

- `main` está protegida: **nadie hace push directo**. Única excepción: el mantenedor del proyecto ([@judare](https://github.com/judare)).
- Crea tu rama desde `main` con un prefijo claro:

| Prefijo | Para qué |
|---|---|
| `data/` | Casos o marcas nuevos o corregidos |
| `feat/` | Funcionalidad nueva (validación, esquemas) |
| `fix/` | Corrección de un error |
| `docs/` | Documentación |
| `chore/` | CI, configuración |

Ejemplo: `data/acueducto-bogota-dominios-st`

### 3. Commits

Formato [Conventional Commits](https://www.conventionalcommits.org/es/), en inglés y en imperativo, como en el resto de repositorios de Cóndor:

```
feat: add Nequi phishing domains from EcuCERT alert
fix: mark example.com as false positive
docs: explain appeal process
```

Para datos, el tipo es `feat` si agregas casos, `fix` si corriges, `docs` si cambias documentación.

### 4. Pull requests

- **Pequeños.** Un PR con unos pocos casos de una misma fuente se revisa en minutos.
- Enlaza el issue en la descripción: `Cierra #12`.
- Explica **qué** fuente usaste y **cómo** verificaste cada dato. Pega los enlaces de las fuentes.
- Se necesita **al menos 1 aprobación** de [`@proyecto-condor/aprobadores`](https://github.com/orgs/proyecto-condor/teams/aprobadores) (ver `CODEOWNERS`). El autor no cuenta. Única excepción: [@judare](https://github.com/judare), como mantenedor, puede integrar sin aprobación.
- La validación (cuando exista) debe estar en verde.
- Se integra con **squash merge**; el título del PR queda como mensaje del commit, así que escríbelo en formato Conventional Commits.
- Revisar es tan valioso como aportar: si tienes tiempo, revisa el PR de alguien más. Al revisar, abre la fuente y comprueba que dice lo que el registro afirma.

### 5. Idioma

| Qué | Idioma |
|---|---|
| Issues, PRs, documentación, textos de los registros (`lure`, `evidence`, `notes`) | Español |
| Commits, nombres de campos y valores (`status`, `channel`…), identificadores | Inglés |

---

## 🚫 Lo que no aceptamos

- Casos sin fuente pública, o con fuentes que no abriste.
- Dominios inventados, adivinados a partir de un nombre o "probados" visitando el sitio.
- Datos personales, malware o enlaces activos.
- Bloquear dominios oficiales de una marca o plataformas completas.
- Contenido copiado sin licencia compatible con MIT: citamos hechos y enlaces, no copiamos artículos.
- Cambios grandes sin un issue discutido antes.

---

## 🤝 Convivencia

- Respeto siempre. Critica el dato, no a la persona.
- Cero tolerancia con el acoso, la discriminación o los ataques personales.
- Aquí hay gente con muchos niveles de experiencia: las preguntas "básicas" son bienvenidas.
- Los mantenedores pueden editar, cerrar o bloquear lo que rompa estas reglas.

---

## 🔐 ¿Encontraste una vulnerabilidad?

No abras un issue público. Sigue [SECURITY.md](SECURITY.md).

Al contribuir, aceptas que tu aporte se publique bajo la [licencia MIT](LICENSE).
