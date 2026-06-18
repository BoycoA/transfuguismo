import csv
from collections import defaultdict

inpath = "/Users/alejandroboyco/claude_projects/transfuguismo/comisiones/comisiones_miembros.csv"
outpath = "/Users/alejandroboyco/claude_projects/transfuguismo/comisiones/comisiones_wide.csv"

años = ["2021-2022", "2022-2023", "2023-2024", "2024-2025", "2025-2026"]
comisiones = [
    "Agraria", "Ciencia e Innovación", "Comercio Exterior", "Constitución",
    "Consumidor", "Cultura", "Defensa", "Descentralización", "Economía",
    "Educación", "Energía y Minas", "Fiscalización", "Inclusión Social",
    "Inteligencia", "Justicia", "Mujer", "Presupuesto", "Producción",
    "Pueblos Andinos", "Relaciones Exteriores", "Salud",
    "Trabajo y Seguridad social", "Transportes", "Vivienda"
]

with open(inpath, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

data = defaultdict(dict)

for row in rows:
    name = row["congresista"]
    año = row["año"]
    comision = row["comision"]
    cargo = row["cargo"]
    bancada = row["bancada"]

    data[name][f"bancada_{año}"] = bancada
    key = f"{comision}_{año}"
    if key in data[name]:
        existing = data[name][key]
        if cargo != existing:
            data[name][key] = existing + "; " + cargo
    else:
        data[name][key] = cargo

header = ["congresista"]
for año in años:
    header.append(f"bancada_{año}")
for comision in comisiones:
    for año in años:
        header.append(f"{comision}_{año}")

with open(outpath, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    for name in sorted(data.keys()):
        row = [name]
        for col in header[1:]:
            row.append(data[name].get(col, ""))
        writer.writerow(row)

print(f"Written {len(data)} congress members to wide format")
print(f"Columns: {len(header)} (1 name + {len(años)} bancada + {len(comisiones)*len(años)} commission×year)")
