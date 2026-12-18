import json

capoluoghi = {
    "Piemonte": "Torino",
    "Liguria": "Genova",
    "Lombardia": "Milano",
}

capoluoghi2 = {
    "Piemonte": "Torino",
    "Liguria": "Genova",
    "Lombardia": "Milano",
}

json_capoluoghi = json.dumps(capoluoghi, indent=4)

print(json_capoluoghi)
print(type(capoluoghi2))