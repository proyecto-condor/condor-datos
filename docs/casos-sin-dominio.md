# Casos sin dominio concreto

Casos documentados por fuentes públicas **que no nombran un dominio o URL concreto** (o solo uno parcial). No son registros de `threats/` porque no se puede bloquear lo que no se conoce. Si más adelante una fuente publica los dominios, se convierten en registros.

Las fechas son las de publicación de la fuente.

## Colombia

| Caso | Qué dice la fuente | Fuente |
|---|---|---|
| Bancolombia: nueva app (SMS con enlace a sitio falso) | Alerta de las autoridades y del banco sobre un sitio falsificado; no da la dirección. 2025-04-06. | [Noticias RCN](https://www.noticiasrcn.com/economia/estafa-con-la-nueva-app-de-bancolombia-877070) |
| Bancolombia: suplantación del sitio web | Alerta del banco; solo cita su dirección oficial (`bancolombia.com`). 2026-06-18. | [El País (Cali)](https://www.elpais.com.co/economia/bancolombia-alerta-sobre-nuevas-trampas-de-los-delincuentes-asi-puede-ingresar-de-forma-segura-a-su-sitio-web-1830.html) |
| Bancolombia: correos de "cuenta bloqueada" | Campaña con remitente falso `informacion@bancolombia.com.co`; los enlaces usan un subdominio `https` y una redirección que el autor no escribe completos. 2017-03-13. | [ESET](https://www.eset.com/blog/es/hogar/seguridad-digital/phishing-clientes-de-bancolombia) |
| Banco colombiano no nombrado, 2019 | Sitio de phishing con dominio parcialmente oculto en la fuente (`desbloqueXXXXX.com`), ya dado de baja. 2019-12-20. Otro caso del mismo autor (2019-06-05) no da dominio. | [ESET](https://www.eset.com/blog/es/hogar/seguridad-digital/sitio-suplanta-identidad-entidad-financiera-colombia-robar-informacion-clientes) |
| Davivienda: suplantación del sitio | Boletín del CSIRT de Gobierno (MinTIC) del 2019-02-27 sobre una alerta de ColCERT: fraude a más de 50 funcionarios en dos entidades; no da el dominio. | [Boletín MinTIC](https://comunicarte.idartes.gov.co/sites/default/files/archivo_noticias/boletin_phishing_davivienda_febrero_2019.pdf) |
| SOAT: más de 20 sitios falsos de aseguradoras | ESET cuenta "más de veinte sitios", sin nombrarlos. 2023-12-15 (repetido por RCN el 2025-03-26). | [ESET](https://www.eset.com/blog/es/hogar/seguridad-digital/colombia-sitios-falsos-para-tramitar-el-soat-estafan-y-roban-informacion) |
| SIMIT y multas de tránsito (SMS) | Fedemunicipios lista remitentes (cortos) y dice que los sitios falsos imitan al SIMIT; no da dominios. 2026-11-19. Portal oficial: `www.fcm.org.co/simit`. | [Portafolio](https://www.portafolio.co/negocios/vehiculo/simit-lanza-alerta-por-mensajes-falsos-de-multas-de-transito-asi-estan-intentando-estafar-a-los-conductores-506654) |
| SIMIT en Bogotá: enlace falso | La Secretaría de Seguridad de Bogotá cita solo un fragmento parcial, `.dctosviales.com/2026` (falta el subdominio). 2026-04-02. | [Bogotá.gov.co](https://bogota.gov.co/mi-ciudad/seguridad/bogota-alerta-por-mensajes-falsos-que-suplantan-multas-de-transito) |
| Registraduría: sitios falsos para votantes | Alerta de la Registraduría; solo cita `www.registraduria.gov.co` como oficial. 2026-03-06. | [El País (Cali)](https://www.elpais.com.co/colombia/registraduria-advierte-sobre-paginas-falsas-que-roban-datos-de-votantes-asi-puede-evitar-ser-enganado-0654.html) |
| Acueducto de Bogotá: anuncios falsos de pago | La EAAB alerta de anuncios falsos; no da dominios (algunos aparecen en el informe de Lumu, ya registrados). 2025-08-16. | [Bogotá.gov.co](https://bogota.gov.co/mi-ciudad/habitat/acueducto-de-bogota-alerta-paginas-falsas-para-el-pago-de-la-factura) |
| Kaspersky: 33 dominios de portales de pago de energía y telefonía | Kaspersky habla de "al menos 33 dominios maliciosos", sin listarlos. 2025-08-25. | [Portafolio](https://www.portafolio.co/tecnologia/cuidado-al-pagar-la-factura-de-la-luz-asi-buscan-robarle-los-ciberdelincuentes-638410) |
| Kaspersky: campaña Bre-B (más de 10 dominios) | Segunda cobertura sin lista de dominios (la lista está en una imagen). 2025-12-12. Los 10 dominios de la nota de El Tiempo sí están registrados. | [La Nota Económica](https://lanotaeconomica.com.co/movidas-empresarial/detectan-nueva-ola-de-estafas-que-imitan-bre-b-y-roban-credenciales-bancarias-en-plena-temporada-navidena/) |
| Impuesto vehicular | Alerta de Kaspersky sobre copias de portales oficiales; sin dominios. 2026-04-21. | [El Espectador](https://www.elespectador.com/autos/alerta-por-estafa-en-el-pago-del-impuesto-vehicular-asi-operan-las-paginas-falsas/) |
| Shadow Parasite (Lumu): 288 dominios, 47 marcas | Lumu cuenta 288 dominios falsos; la cobertura no los lista. 2026-10-14. Parte está en el informe de Lumu de junio de 2026, ya registrado. | [Impacto TIC](https://impactotic.co/formatos/noticias-tic/shadow-parasite-fraude-digital-colombia/) |
| DIAN: declaración de renta | Alerta con remitente de ejemplo `noreply@corebridge.net` y un "portal web falso" sin dirección. 2026-08-26. Correos oficiales: `@dian.gov.co`. | [Noticias RCN](https://www.noticiasrcn.com/economia/declaracion-renta-2026-colombia-dian-estafa-1054114) |
| Fraudes de Bre-B / Davivienda / Scotiabank Colpatria (SMS) | Las notas no dan dominios. | [Vanguardia, 2025-08-30](https://www.vanguardia.com/economia/2025/08/30/nueva-estafa-digital-en-colombia-asi-roban-cuentas-bancarias-con-un-solo-mensaje-de-texto/) |

## Ecuador

| Caso | Qué dice la fuente | Fuente |
|---|---|---|
| Correos del Ecuador: correo falso | Primicias describe el correo (la dirección está en una imagen). 2025-03-13. | [Primicias](https://www.primicias.ec/economia/empresas/estafa-falso-correo-electronico-correos-ecuador-91614) |
| SRI: enlaces por WhatsApp y SMS | Alerta del SRI; sin dominios. Dominio oficial: `*.gob.ec`. 2026-07-31. | [Primicias](https://www.primicias.ec/economia/sri-enlaces-estafas-whatsapp-phishing-claves-informacion-personal-129253/) |
| SRI, ANT, IESS: mensajes y correos falsos | Sin dominios concretos. 2026-05-07. | [Teleamazonas](https://www.teleamazonas.com/actualidad/noticias/sociedad/estafas-mensajes-correos-falsos-sri-ant-ecuador/) |
| SMS falsos de telecomunicaciones (CNT) | Alerta del EcuCERT sobre mensajes con enlaces y PDF; sin dominios. 2025-08-30. | [El Universo](https://www.eluniverso.com/noticias/ecuador/ecuador-alerta-sobre-ciberataque-a-traves-de-sms-nota/) |
| Zimbra: campaña masiva de phishing | ESET: Ecuador es de los países más afectados; sin dominios. 2023-08-25. | [Primicias](https://primicias.ec/noticias/tecnologia/ecuador-ataque-phishing-usuarios) |
| Banco de Ecuador y Colombia atacados por un préstamo falso | Group-IB: una marca financiera de Colombia y otra de Ecuador, sin listar dominios (solo para clientes). 2026-01-21. | [Group-IB](https://www.group-ib.com/blog/peru-digital-loan-scam/) |
| Astaroth (troyano bancario) | Alerta AL-2026-002 del EcuCERT con dominios C2, pero no los atribuye a Ecuador ni a una marca ecuatoriana. 2026-01-16. | [EcuCERT](https://www.ecucert.gob.ec/wp-content/uploads/2026/01/Al-2026-002-Malware-Astaroth.pdf) |
