<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.png">
    <img src=".github/assets/banner.png" width="830" alt="Proyecto Cóndor · condor-datos: La base abierta de sitios fraudulentos">
  </picture>
</p>

<p align="center">
  <b>La base abierta de amenazas de Proyecto Cóndor.</b><br>
  Sitios de phishing y malware que atacan a personas en Colombia y Ecuador,<br>
  con fuente y evidencia públicas, para que cualquiera los bloquee.
</p>

<p align="center">
  <img alt="Licencia MIT" src="https://img.shields.io/badge/licencia-MIT-E4484A?style=flat-square">
  <img alt="Datos abiertos" src="https://img.shields.io/badge/datos-abiertos-2B2B2E?style=flat-square">
  <img alt="Colombia y Ecuador" src="https://img.shields.io/badge/cobertura-Colombia%20%C2%B7%20Ecuador-F59792?style=flat-square">
  <img alt="Formato YAML y JSON" src="https://img.shields.io/badge/formato-YAML%20%C2%B7%20JSON-18181A?style=flat-square">
  <img alt="PRs bienvenidos" src="https://img.shields.io/badge/PRs-bienvenidos-2EA043?style=flat-square">
</p>

<p align="center">
  <a href="#que-es">Qué es</a> ·
  <a href="#descargar">Descargar</a> ·
  <a href="#como-usarla">Cómo usarla</a> ·
  <a href="#aportar">Aportar un caso</a> ·
  <a href="#apelar">Apelar</a> ·
  <a href="#privacidad">Privacidad</a>
</p>

---

> [!NOTE]
> **Cada sitio tiene una fuente pública**, tomada de alertas de CSIRT, de las propias marcas, de prensa e investigación de proveedores de seguridad. Casi todos son `reported`: una fuente pública los señala, no los hemos verificado nosotros. Los `confirmed` vienen de una alerta oficial. Lee [qué significa cada estado](docs/adr/0006-fuentes-estados-y-fechas.md) antes de bloquear.

<a id="que-es"></a>

## 🗂️ Qué es

Un catálogo **abierto y revisable** de sitios que suplantan bancos, billeteras, servicios públicos y entidades del Estado, o que reparten malware. Cada sitio es un archivo con su dominio, la marca suplantada, el país, el estado, la fecha, las fuentes y cómo se verificó.

Es el repositorio de datos de [Proyecto Cóndor](https://github.com/proyecto-condor/condor-apps), una iniciativa abierta de personas que quieren reducir el fraude. No es una fundación ni una empresa. Su lema: **un mundo sin fraude**.

| | |
|---|---|
| **Qué contiene** | Un archivo YAML por amenaza en [`threats/`](threats/), las marcas en [`brands/`](brands/) y la lista para bloquear en [`exports/`](exports/). |
| **Qué no contiene** | Datos de víctimas, binarios de malware (solo su hash `SHA-256`) ni casos sin un sitio concreto (ver [`docs/casos-sin-dominio.md`](docs/casos-sin-dominio.md)). |
| **Quién la mantiene** | Personas, por pull request. Más adelante, también el analizador de [`condor-backend`](https://github.com/proyecto-condor/condor-backend), que regenerará los exportes cada día. |
| **Licencia** | MIT para el código y para los datos ([ADR 0003](docs/adr/0003-licencia-mit-para-codigo-y-datos.md)). Úsalos, mejóralos y compártelos. |

<a id="descargar"></a>

## 📥 Descargar los datos

| Qué | Para quién | Archivo |
|---|---|---|
| **Excel 🇨🇴 Colombia** (última versión) | Personas, empresas, periodistas | [**condor-datos-co.xlsx**](https://github.com/proyecto-condor/condor-datos/releases/latest/download/condor-datos-co.xlsx) |
| **Excel 🇪🇨 Ecuador** (última versión) | Personas, empresas, periodistas | [**condor-datos-ec.xlsx**](https://github.com/proyecto-condor/condor-datos/releases/latest/download/condor-datos-ec.xlsx) |
| **Lista de bloqueo** | Proveedores de internet, DNS, firewalls | [`exports/domains.txt`](exports/domains.txt) |
| **Registros completos** | Desarrolladores e investigadores | [`exports/threats.json`](exports/threats.json) |
| **Índice para leer en GitHub** | Cualquiera | [`threats/INDEX.md`](threats/INDEX.md) |

Cada caso trae el sitio, la empresa suplantada, el sector, el país, las fechas, cómo llega a la víctima, el gancho, los datos que pide y la fuente. En el Excel y el índice los sitios van desactivados (`hxxps`, `[.]`) para que nadie haga clic por error; en los archivos para máquinas van tal cual.

Los Excel se regeneran con cada versión; las anteriores están en [Releases](https://github.com/proyecto-condor/condor-datos/releases).

<a id="como-usarla"></a>

## 🧰 Cómo usarla

| Si eres… | Usa… |
|---|---|
| 🌐 **Proveedor de internet o DNS** | [`exports/domains.txt`](exports/domains.txt) como lista de bloqueo (RPZ, filtro DNS). Un dominio por línea. Los dominios de plataformas compartidas (`vercel.app`, `duckdns.org`…) aparecen por subdominio: **no bloquees la plataforma**. |
| 🏦 **Banco, empresa o entidad suplantada** | Busca tu marca en [`threats/`](threats/) y [`brands/`](brands/). Corrige tus dominios oficiales y tu contacto de seguridad con un PR, y denuncia lo que falte. |
| 🔬 **Investigador o periodista** | [`exports/threats.json`](exports/threats.json) tiene todos los campos y todas las fuentes. Cada dato se puede rastrear hasta su fuente. |
| 📱 **Una app o un servicio** | Lee `exports/` y respeta `status`: bloquea `confirmed` siempre; `reported` si aceptas el riesgo; saca lo que pase a `false_positive` de inmediato. |

```sh
# La lista para bloquear, sin comentarios
grep -v '^#' exports/domains.txt

# Solo lo confirmado por una fuente oficial (necesita yq)
yq -r 'select(.status == "confirmed") | .domain' threats/*/*/*.yaml
```

### Un registro (ejemplo ficticio)

```yaml
id: cnd-2026-000000
indicator: "https://pagos-marca.example/login"              # para máquinas
indicator_defanged: "hxxps://pagos-marca[.]example/login"   # para personas
indicator_kind: url                                          # domain | url
domain: "pagos-marca.example"                                # el sitio a bloquear
type: phishing                                               # phishing | malware
brand: marca-ejemplo
brand_name: "Marca de ejemplo"
sector: bank
country: EC                                                  # CO | EC
status: confirmed                                            # reported | confirmed | down | false_positive
first_seen: "2026-01-15"                                     # la fecha más antigua conocida
reported_at: "2026-01-16"                                    # publicación de la fuente
channel: email                                               # sms | whatsapp | email | social_media | search_ads | web | unknown
lure: "Correo que pide actualizar los datos de la cuenta"
data_targeted: [credentials]
infrastructure: { ip: null, hosting: null, registrar: null, tld: "example", created_at: null }
campaign: null                                               # null = la fuente no lo dice
actor: null
sources: [...]      # url, publisher, date, kind
evidence: { description: "..." }
verification: { verified_by: "...", method: "..." }
notes: "..."
```

El detalle de campos está en [`schema/`](schema/); las decisiones, en [`docs/adr/`](docs/adr/).

<a id="aportar"></a>

## 🔎 Aportar un caso

1. **Busca una fuente pública** que nombre el sitio: una alerta de una marca o de un CSIRT, una nota de prensa, un informe técnico. Sin fuente no entra.
2. **Abre un issue** con la plantilla [Reportar un sitio de phishing o malware](../../issues/new?template=nuevo-caso.yml), o un PR con un archivo nuevo en `threats/<país>/<marca>/` (copia uno existente).
3. **Escribe el sitio desactivado** en issues y PRs: `hxxps://sitio-falso[.]com`. En el YAML, `indicator` va sin desactivar y `indicator_defanged` desactivado.
4. **No visites el sitio** ni subas malware. Si hay un archivo, solo su `SHA-256`.
5. **No inventes nada**: ni dominios, ni fechas, ni fuentes. Si la fuente no dice algo, déjalo como lo dice y anota la duda en `notes`.

Todas las reglas, en [CONTRIBUTING.md](CONTRIBUTING.md).

<a id="apelar"></a>

## 🙋 Apelar un falso positivo

¿Tu sitio es legítimo y aparece aquí? Lamentamos el error y lo atendemos **antes que cualquier otra cosa**.

1. Abre un issue con la plantilla [Falso positivo](../../issues/new?template=falso-positivo.yml).
2. Dinos el dominio, quién eres y cómo comprobarlo.
3. Respondemos en **72 horas**. Si era legítimo, el registro pasa a `false_positive` y **sale de las listas de bloqueo en el mismo exporte**. No se borra: queda como rastro público de la corrección ([ADR 0005](docs/adr/0005-apelaciones-y-falsos-positivos.md)).

<a id="privacidad"></a>

## 🔒 Privacidad

- Aquí no hay datos de personas: solo sitios de los delincuentes, con sus fuentes públicas.
- Nunca se guardan direcciones de víctimas, mensajes completos ni cadenas de consulta con identificadores.
- Los archivos tienen dominios maliciosos reales como texto: no los abras en un navegador.
- Cóndor jamás envía el historial de navegación de nadie. Quienes usan la base lo hacen sin enviarnos nada.

## 🧩 El ecosistema

| Repositorio | Qué contiene | |
|---|---|---|
| [`condor-apps`](https://github.com/proyecto-condor/condor-apps) | Apps móviles para Android e iOS | |
| [`condor-desktop`](https://github.com/proyecto-condor/condor-desktop) | App de escritorio para Windows, macOS y Linux | |
| [`condor-web`](https://github.com/proyecto-condor/condor-web) | Sitio web: descargas, buscador de sitios fraudulentos, reportes y empresas | |
| [`condor-backend`](https://github.com/proyecto-condor/condor-backend) | Ingesta, analizador IA, API, denuncias y exportes | |
| `condor-datos` | La base abierta de amenazas | 📍 **estás aquí** |

## 📚 Documentación

[`docs/`](docs/): [arquitectura](docs/architecture.md), [especificación](docs/specs/0001-condor-datos-primer-alcance.md) y [decisiones (ADR)](docs/adr/).

## 🔐 Seguridad

¿Encontraste una vulnerabilidad en este repositorio? No abras un issue público: sigue nuestra [política de seguridad](SECURITY.md).

## 📄 Licencia

[MIT](LICENSE), para el código y para los datos. Los textos y enlaces de terceros que citamos conservan los derechos de sus autores.

---

<p align="center">
  <img src=".github/assets/logo.svg" width="96" alt="Cóndor"><br>
  <sub>Hecho en los Andes por personas que creen en <b>un mundo sin fraude</b>.</sub>
</p>
