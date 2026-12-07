<p align="center">
  <img src=".github/assets/logo.svg" width="132" alt="Logo de Proyecto Cóndor">
</p>

<h1 align="center">condor-datos</h1>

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
  <a href="#los-sitios">Los sitios</a> ·
  <a href="#como-usarla">Cómo usarla</a> ·
  <a href="#aportar">Aportar un caso</a> ·
  <a href="#apelar">Apelar</a> ·
  <a href="#privacidad">Privacidad</a>
</p>

---

> [!NOTE]
> **Primer lote: 57 sitios con fuente pública**, tomados de alertas de CSIRT, de las propias marcas, de prensa e investigación de proveedores de seguridad. Casi todos son `reported`: una fuente pública los señala, no los hemos verificado nosotros. Los `confirmed` vienen de una alerta oficial. Lee [qué significa cada estado](docs/adr/0006-fuentes-estados-y-fechas.md) antes de bloquear.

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

<a id="los-sitios"></a>

## 🎯 Los sitios

Estos son los sitios que se deben bloquear. Aquí van desactivados (`hxxps`, `[.]`) para que nadie haga clic por error; en los archivos para máquinas van tal cual.

| Sitio (desactivado) | Empresa | País | Tipo | Estado | Gancho | Primera vez visto | Fuente |
|---|---|---|---|---|---|---|---|
| `nequi-verifica[.]com` | Nequi | CO | phishing | reported | n/d | 2025-07-09 | [Noticias RCN](https://www.noticiasrcn.com/economia/links-mas-peligrosos-en-colombia-asi-son-las-estafas-digitales-910585) |
| `daviplata-seguridad[.]net` | Daviplata | CO | phishing | reported | n/d | 2025-07-09 | [Noticias RCN](https://www.noticiasrcn.com/economia/links-mas-peligrosos-en-colombia-asi-son-las-estafas-digitales-910585) |
| `bancolombia-servicio[.]top` | Bancolombia | CO | phishing | reported | n/d | 2025-07-09 | [Noticias RCN](https://www.noticiasrcn.com/economia/links-mas-peligrosos-en-colombia-asi-son-las-estafas-digitales-910585) |
| `tu-llaveya[.]com` | Bre-B (sistema de pagos inmediatos) | CO | phishing | reported | Bre-B y el registro de llaves digitales; el SMS lleva a un portal que copia a una entidad financiera | 2025-07-27 | [El Tiempo (cita a Kaspersky)](https://www.eltiempo.com/economia/finanzas-personales/cuidado-campana-de-phishing-aprovecha-el-auge-de-bre-b-y-las-llaves-digitales-en-colombia-para-robar-datos-bancarios-3474814) |
| `pagos-enel[.]st` | Enel Colombia (antes Codensa) | CO | phishing | reported | Portal falso de pago de facturas de servicios y entidades financieras (PSE y Bre-B) | 2026-06-25 | [Lumu Technologies](https://lumu.io/blog/seo-poisoning-payment-gateway-fraud/amp/) |
| `epmpagos[.]st` | Empresas Públicas de Medellín (EPM) | CO | phishing | reported | Portal falso de pago de facturas de servicios y entidades financieras (PSE y Bre-B) | 2026-06-25 | [Lumu Technologies](https://lumu.io/blog/seo-poisoning-payment-gateway-fraud/amp/) |
| `pasp-gov[.]co3auth111[.]website` | Ministerio de Relaciones Exteriores (Cancillería) de Colombia | CO | phishing | confirmed | Citas para pasaporte | 2026-06-04 | [Vanguardia (cita la alerta del Ministerio de Relaciones Exteriores)](https://www.vanguardia.com/colombia/2026/06/04/cancilleria-denuncia-una-pagina-web-falsa-que-estafa-con-citas-para-el-pasaporte) |
| `edificiobaldeares[.]linkpc[.]net` | DIAN | CO | malware | reported | Falso aviso de embargo de la DIAN | 2024-09-05 | [Zscaler ThreatLabz](https://zscaler.com/blogs/security-research/blindeagle-targets-colombian-insurance-sector-blotchyquasar) |
| `hxxps://mybank[.]toc[.]com[.]ec/login` | Banco Pichincha | EC | phishing | confirmed | Correo que invita a ingresar a enlaces que suplantan la página del banco | 2022-02-25 | [EcuCERT (ARCOTEL), alerta EC-2022-41](https://www.ecucert.gob.ec/wp-content/uploads/2022/04/EC-2022-41-Aviso-de-seguridad-Campana-de-phishing-Banco-Pichincha-1.pdf) |
| `hxxps://coopatuntaqui[.]com/` | Cooperativa de Ahorro y Crédito Atuntaqui | EC | phishing | confirmed | Solicitud de crédito en un enlace que suplanta a la cooperativa | 2022-03-04 | [EcuCERT (ARCOTEL), alerta EC-2022-43](https://www.ecucert.gob.ec/wp-content/uploads/2022/04/EC-2022-43-Aviso-de-seguridad-Campana-de-phishing-Cooperativa-Atuntaqui-1.pdf) |
| `crese-pichin-ecuayuda[.]vercel[.]app` | Banco Pichincha | EC | phishing | reported | Página titulada 'Banco Pichincha' en un subdominio de Vercel | 2026-04-21 | [urlquery](https://urlquery.net/report/e853c40c-ece2-4834-8b36-258982dc9f8a) |
| `descuentossplus[.]store` | Fybeca | EC | phishing | reported | Kit La Roche-Posay por USD 10,50 a cambio de una falsa encuesta | 2026-02-27 | [Ecuador Chequea](https://ecuadorchequea.com/fybeca-estafa-facebook-kit-la-roche-posay-ia/) |
| `bonosecuador[.]com` | Ministerio de Inclusión Económica y Social (MIES) y bonos del Estado | EC | phishing | reported | Bono del Estado anunciado en un video falso del presidente | 2025-12-10 | [Ecuador Chequea](https://ecuadorchequea.com/la-fabrica-de-bonos-falsos-investigacion/) |

👉 **Los casos completos, uno por renglón: [`threats/INDEX.md`](threats/INDEX.md).** La lista para bloquear: [`exports/domains.txt`](exports/domains.txt).

📥 **Descarga en Excel (última versión):**

| País | Excel |
|---|---|
| 🇨🇴 Colombia | [**condor-datos-co.xlsx**](https://github.com/proyecto-condor/condor-datos/releases/latest/download/condor-datos-co.xlsx) |
| 🇪🇨 Ecuador | [**condor-datos-ec.xlsx**](https://github.com/proyecto-condor/condor-datos/releases/latest/download/condor-datos-ec.xlsx) |

Se regeneran con cada versión; las anteriores están en [Releases](https://github.com/proyecto-condor/condor-datos/releases).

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

### Un registro

```yaml
id: cnd-2026-000051
indicator: "https://mybank.toc.com.ec/login"                 # para máquinas
indicator_defanged: "hxxps://mybank[.]toc[.]com[.]ec/login"   # para personas
indicator_kind: url                                          # domain | url
domain: "mybank.toc.com.ec"                                  # el sitio a bloquear
type: phishing                                               # phishing | malware
brand: banco-pichincha
brand_name: "Banco Pichincha"
sector: bank
country: EC                                                  # CO | EC
status: confirmed                                            # reported | confirmed | down | false_positive
first_seen: "2022-02-25"                                     # la fecha más antigua conocida
reported_at: "2022-02-25"                                    # publicación de la fuente
channel: email                                               # sms | whatsapp | email | social_media | search_ads | web | unknown
lure: "Correo que invita a ingresar a enlaces que suplantan la página del banco"
data_targeted: [credentials]
infrastructure: { ip: null, hosting: null, registrar: null, tld: "ec", created_at: null }
campaign: null                                               # null = la fuente no lo dice
actor: null
sources: [...]      # url, publisher, date, kind
evidence: { description: "..." }
verification: { verified_by: "EcuCERT (ARCOTEL)", method: "..." }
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
  <img src=".github/assets/logo.svg" width="36" alt=""><br>
  <sub>Hecho en los Andes por personas que creen en <b>un mundo sin fraude</b>.</sub>
</p>
