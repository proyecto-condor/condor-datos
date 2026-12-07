"""Consolidates the threats and brands of one country into an Excel workbook.

Usage: python scripts/build_xlsx.py <country> <output.xlsx> [version]
Example: python scripts/build_xlsx.py co condor-datos-co.xlsx v1.2.0
"""
import glob
import sys
from collections import Counter
from datetime import date

import yaml
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill("solid", fgColor="18181A")
HEADER_FONT = Font(bold=True, color="F4E9E6")
LINK_FONT = Font(color="C21F26", underline="single")

THREAT_COLUMNS = [
    ("Id", lambda t: t["id"], 16),
    ("Sitio (desactivado)", lambda t: defang(t["domain"]), 36),
    ("Dominio a bloquear", lambda t: t["domain"], 36),
    ("Indicador original", lambda t: defang(t["indicator"]), 44),
    ("Empresa", lambda t: t.get("brand_name"), 30),
    ("Marca (id)", lambda t: t["brand"], 22),
    ("Sector", lambda t: t.get("sector"), 14),
    ("País", lambda t: t["country"], 6),
    ("Tipo", lambda t: t["type"], 10),
    ("Estado", lambda t: t["status"], 12),
    ("Canal", lambda t: t.get("channel"), 14),
    ("Gancho", lambda t: t.get("lure"), 50),
    ("Datos que pide", lambda t: join(t.get("data_targeted")), 24),
    ("Primera vez visto", lambda t: t.get("first_seen"), 14),
    ("Publicado", lambda t: t.get("reported_at"), 12),
    ("Campaña", lambda t: t.get("campaign"), 16),
    ("Actor", lambda t: t.get("actor"), 16),
    ("IP", lambda t: (t.get("infrastructure") or {}).get("ip"), 16),
    ("Hosting", lambda t: (t.get("infrastructure") or {}).get("hosting"), 18),
    ("Registrador", lambda t: (t.get("infrastructure") or {}).get("registrar"), 18),
    ("Verificado por", lambda t: (t.get("verification") or {}).get("verified_by"), 24),
    ("Fuente", lambda t: t["sources"][0]["publisher"], 24),
    ("Enlace de la fuente", lambda t: t["sources"][0]["url"], 40),
    ("Otras fuentes", lambda t: " ".join(s["url"] for s in t["sources"][1:]) or None, 30),
    ("Notas", lambda t: t.get("notes"), 60),
]


def defang(value):
    return value.replace("http", "hxxp", 1).replace(".", "[.]") if value else value


def join(values):
    return ", ".join(values) if values else None


def cell_value(value):
    if isinstance(value, list):
        return join([str(v) for v in value])
    if isinstance(value, date):
        return value.isoformat()
    return value


def load(pattern):
    records = []
    for path in sorted(glob.glob(pattern, recursive=True)):
        with open(path, encoding="utf-8") as handle:
            records.append(yaml.safe_load(handle))
    return records


def write_header(sheet, titles, widths):
    sheet.append(titles)
    for index, width in enumerate(widths, start=1):
        cell = sheet.cell(row=1, column=index)
        cell.fill, cell.font = HEADER_FILL, HEADER_FONT
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        sheet.column_dimensions[get_column_letter(index)].width = width
    sheet.freeze_panes = "C2"
    sheet.row_dimensions[1].height = 30


def threats_sheet(book, threats):
    sheet = book.active
    sheet.title = "Casos"
    write_header(sheet, [c[0] for c in THREAT_COLUMNS], [c[2] for c in THREAT_COLUMNS])
    link_col = [c[0] for c in THREAT_COLUMNS].index("Enlace de la fuente") + 1
    for threat in threats:
        sheet.append([cell_value(c[1](threat)) for c in THREAT_COLUMNS])
        cell = sheet.cell(row=sheet.max_row, column=link_col)
        cell.hyperlink, cell.font = cell.value, LINK_FONT
    sheet.auto_filter.ref = sheet.dimensions


def brands_sheet(book, brands, threats):
    sheet = book.create_sheet("Marcas")
    write_header(sheet, ["Marca (id)", "Empresa", "Sector", "País", "Dominios oficiales", "Casos"], [22, 34, 14, 8, 50, 8])
    per_brand = Counter(t["brand"] for t in threats)
    for brand in brands:
        slug = brand.get("slug")
        sheet.append([slug, brand.get("name"), brand.get("sector"), join(brand.get("countries")),
                      join(brand.get("official_domains")), per_brand.get(slug, 0)])
    sheet.auto_filter.ref = sheet.dimensions


COUNTRY_NAMES = {"CO": "Colombia", "EC": "Ecuador"}


def summary_sheet(book, threats, version, country):
    sheet = book.create_sheet("Resumen", 0)
    sheet.column_dimensions["A"].width, sheet.column_dimensions["B"].width = 34, 12
    sheet.append([f"Proyecto Cóndor · condor-datos · {COUNTRY_NAMES.get(country, country)}", version])
    sheet["A1"].font = Font(bold=True, size=14)
    sheet.append(["Generado", date.today().isoformat()])
    sheet.append(["Casos", len(threats)])
    sheet.append(["Dominios bloqueables", len({t["domain"] for t in threats if t["status"] in ("reported", "confirmed")})])
    for title, key in [("Por estado", "status"), ("Por tipo", "type"), ("Por sector", "sector"), ("Por canal", "channel")]:
        sheet.append([])
        sheet.append([title])
        sheet.cell(row=sheet.max_row, column=1).font = Font(bold=True)
        for value, count in Counter(t.get(key) or "n/d" for t in threats).most_common():
            sheet.append([value, count])
    sheet.append([])
    sheet.append(["Las URLs de la hoja Casos están desactivadas (hxxp, [.]). La columna \"Dominio a bloquear\" va sin desactivar, para máquinas."])


def main():
    country, output = sys.argv[1].upper(), sys.argv[2]
    version = sys.argv[3] if len(sys.argv) > 3 else ""
    threats = sorted(load(f"threats/{country.lower()}/**/cnd-*.yaml"), key=lambda t: (t["brand"], t["id"]))
    brands = sorted((b for b in load("brands/*.yaml") if country in (b.get("countries") or [])), key=lambda b: b.get("slug") or "")
    book = Workbook()
    threats_sheet(book, threats)
    brands_sheet(book, brands, threats)
    summary_sheet(book, threats, version, country)
    book.save(output)
    print(f"{output}: {country}, {len(threats)} casos, {len(brands)} marcas")


if __name__ == "__main__":
    main()
