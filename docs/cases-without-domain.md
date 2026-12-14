# Cases without a concrete domain

Cases documented by public sources **that do not name a concrete domain or URL** (or only a partial one). They are not records in `threats/` because you cannot block what you do not know. If a source later publishes the domains, they become records.

Dates are the publication dates of the source.

## Colombia

| Case | What the source says | Source |
|---|---|---|
| Bancolombia: new app (SMS with a link to a fake site) | Alert from the authorities and the bank about a forged site; it does not give the address. 2025-04-06. | [Noticias RCN](https://www.noticiasrcn.com/economia/estafa-con-la-nueva-app-de-bancolombia-877070) |
| Bancolombia: website impersonation | Alert from the bank; it only cites its official address (`bancolombia.com`). 2026-06-18. | [El País (Cali)](https://www.elpais.com.co/economia/bancolombia-alerta-sobre-nuevas-trampas-de-los-delincuentes-asi-puede-ingresar-de-forma-segura-a-su-sitio-web-1830.html) |
| Bancolombia: "blocked account" emails | Campaign with a fake sender `informacion@bancolombia.com.co`; the links use an `https` subdomain and a redirect that the author does not write out in full. 2017-03-13. | [ESET](https://www.eset.com/blog/es/hogar/seguridad-digital/phishing-clientes-de-bancolombia) |
| Unnamed Colombian bank, 2019 | Phishing site with a partially hidden domain in the source (`desbloqueXXXXX.com`), already taken down. 2019-12-20. Another case by the same author (2019-06-05) gives no domain. | [ESET](https://www.eset.com/blog/es/hogar/seguridad-digital/sitio-suplanta-identidad-entidad-financiera-colombia-robar-informacion-clientes) |
| Davivienda: site impersonation | Bulletin from the Government CSIRT (MinTIC) of 2019-02-27 about a ColCERT alert: fraud against more than 50 officials in two entities; it does not give the domain. | [MinTIC bulletin](https://comunicarte.idartes.gov.co/sites/default/files/archivo_noticias/boletin_phishing_davivienda_febrero_2019.pdf) |
| SOAT: more than 20 fake insurer sites | ESET reports "more than twenty sites", without naming them. 2023-12-15 (repeated by RCN on 2025-03-26). | [ESET](https://www.eset.com/blog/es/hogar/seguridad-digital/colombia-sitios-falsos-para-tramitar-el-soat-estafan-y-roban-informacion) |
| SIMIT and traffic fines (SMS) | Fedemunicipios lists (short) senders and says the fake sites imitate the SIMIT; it gives no domains. 2026-11-19. Official portal: `www.fcm.org.co/simit`. | [Portafolio](https://www.portafolio.co/negocios/vehiculo/simit-lanza-alerta-por-mensajes-falsos-de-multas-de-transito-asi-estan-intentando-estafar-a-los-conductores-506654) |
| SIMIT in Bogotá: fake link | The Bogotá Security Secretariat cites only a partial fragment, `.dctosviales.com/2026` (the subdomain is missing). 2026-04-02. | [Bogotá.gov.co](https://bogota.gov.co/mi-ciudad/seguridad/bogota-alerta-por-mensajes-falsos-que-suplantan-multas-de-transito) |
| Registraduría: fake sites for voters | Alert from the Registraduría; it only cites `www.registraduria.gov.co` as official. 2026-03-06. | [El País (Cali)](https://www.elpais.com.co/colombia/registraduria-advierte-sobre-paginas-falsas-que-roban-datos-de-votantes-asi-puede-evitar-ser-enganado-0654.html) |
| Acueducto de Bogotá: fake payment ads | The EAAB warns about fake ads; it gives no domains (some appear in the Lumu report, already recorded). 2025-08-16. | [Bogotá.gov.co](https://bogota.gov.co/mi-ciudad/habitat/acueducto-de-bogota-alerta-paginas-falsas-para-el-pago-de-la-factura) |
| Kaspersky: 33 domains of energy and telephony payment portals | Kaspersky speaks of "at least 33 malicious domains", without listing them. 2025-08-25. | [Portafolio](https://www.portafolio.co/tecnologia/cuidado-al-pagar-la-factura-de-la-luz-asi-buscan-robarle-los-ciberdelincuentes-638410) |
| Kaspersky: Bre-B campaign (more than 10 domains) | Second coverage without a list of domains (the list is in an image). 2025-12-12. The 10 domains from the El Tiempo article are recorded. | [La Nota Económica](https://lanotaeconomica.com.co/movidas-empresarial/detectan-nueva-ola-de-estafas-que-imitan-bre-b-y-roban-credenciales-bancarias-en-plena-temporada-navidena/) |
| Vehicle tax | Kaspersky alert about copies of official portals; no domains. 2026-04-21. | [El Espectador](https://www.elespectador.com/autos/alerta-por-estafa-en-el-pago-del-impuesto-vehicular-asi-operan-las-paginas-falsas/) |
| Shadow Parasite (Lumu): 288 domains, 47 brands | Lumu counts 288 fake domains; the coverage does not list them. 2026-10-14. Part of them is in the Lumu report of June 2026, already recorded. | [Impacto TIC](https://impactotic.co/formatos/noticias-tic/shadow-parasite-fraude-digital-colombia/) |
| DIAN: income tax return | Alert with an example sender `noreply@corebridge.net` and a "fake web portal" with no address. 2026-08-26. Official emails: `@dian.gov.co`. | [Noticias RCN](https://www.noticiasrcn.com/economia/declaracion-renta-2026-colombia-dian-estafa-1054114) |
| Bre-B / Davivienda / Scotiabank Colpatria frauds (SMS) | The articles give no domains. | [Vanguardia, 2025-08-30](https://www.vanguardia.com/economia/2025/08/30/nueva-estafa-digital-en-colombia-asi-roban-cuentas-bancarias-con-un-solo-mensaje-de-texto/) |

## Ecuador

| Case | What the source says | Source |
|---|---|---|
| Correos del Ecuador: fake email | Primicias describes the email (the address is in an image). 2025-03-13. | [Primicias](https://www.primicias.ec/economia/empresas/estafa-falso-correo-electronico-correos-ecuador-91614) |
| SRI: links via WhatsApp and SMS | Alert from the SRI; no domains. Official domain: `*.gob.ec`. 2026-07-31. | [Primicias](https://www.primicias.ec/economia/sri-enlaces-estafas-whatsapp-phishing-claves-informacion-personal-129253/) |
| SRI, ANT, IESS: fake messages and emails | No concrete domains. 2026-05-07. | [Teleamazonas](https://www.teleamazonas.com/actualidad/noticias/sociedad/estafas-mensajes-correos-falsos-sri-ant-ecuador/) |
| Fake telecom SMS (CNT) | EcuCERT alert about messages with links and PDFs; no domains. 2025-08-30. | [El Universo](https://www.eluniverso.com/noticias/ecuador/ecuador-alerta-sobre-ciberataque-a-traves-de-sms-nota/) |
| Zimbra: mass phishing campaign | ESET: Ecuador is among the most affected countries; no domains. 2023-08-25. | [Primicias](https://primicias.ec/noticias/tecnologia/ecuador-ataque-phishing-usuarios) |
| Ecuador and Colombia bank attacked through a fake loan | Group-IB: one financial brand from Colombia and one from Ecuador, without listing domains (customers only). 2026-01-21. | [Group-IB](https://www.group-ib.com/blog/peru-digital-loan-scam/) |
| Astaroth (banking trojan) | EcuCERT alert AL-2026-002 with C2 domains, but it does not attribute them to Ecuador or to an Ecuadorian brand. 2026-01-16. | [EcuCERT](https://www.ecucert.gob.ec/wp-content/uploads/2026/01/Al-2026-002-Malware-Astaroth.pdf) |
