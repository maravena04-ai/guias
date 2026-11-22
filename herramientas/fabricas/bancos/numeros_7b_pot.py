from aplicar import S, V, T

CARPETA = "contenido/numeros/7B/potencias"

ITEMS = [
    T("10", "M", "Une cada número con su notación científica.", [("$45.000$", r"$4{,}5\cdot10^4$"), ("$3.000.000$", r"$3\cdot10^6$"), ("$720$", r"$7{,}2\cdot10^2$")], [r"$45\cdot10^3$"]),
    T("12", "M", "Une cada medida con su escritura en potencias de $10$.", [("distancia Tierra–Sol: $150.000.000$ km", r"$1{,}5\cdot10^8$ km"), ("población de Chile: unos $20.000.000$", r"$2\cdot10^7$"), ("un milenio: $1.000$ años", r"$10^3$ años")], [r"$1{,}5\cdot10^9$ km"]),
]
