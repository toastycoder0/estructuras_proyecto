valores_de_estatus = ["Recibido", "En Bodega Origen",
                      "En Camino", "Listo en Destino", "Entregado"]

vistas = ["Pedidos", "Sucursales", "Historial"]

sucursales = [
    "Centro A",
    "Centro B",
    "Centro C",
    "Centro D",
    "Centro E",
    "Centro F",
]

RUTAS = [
    ("Centro A", "Centro B", 120),
    ("Centro A", "Centro C", 250),
    ("Centro B", "Centro D", 80),
    ("Centro C", "Centro E", 140),
    ("Centro D", "Centro F", 200),
    ("Centro E", "Centro F", 60),
    ("Centro B", "Centro C", 190),
    ("Centro D", "Centro E", 90),
]

PAQUETES_INICIALES = [
    {"remitente": "Carlos",    "origen": "Centro A", "destino": "Centro C"},
    {"remitente": "Ana",       "origen": "Centro B", "destino": "Centro D"},
    {"remitente": "Luis",      "origen": "Centro C", "destino": "Centro E"},
    {"remitente": "María",     "origen": "Centro D", "destino": "Centro F"},
    {"remitente": "Pedro",     "origen": "Centro E", "destino": "Centro A"},
    {"remitente": "Lucía",     "origen": "Centro F", "destino": "Centro B"},
    {"remitente": "Jorge",     "origen": "Centro A", "destino": "Centro D"},
    {"remitente": "Elena",     "origen": "Centro B", "destino": "Centro E"},
    {"remitente": "Miguel",    "origen": "Centro C", "destino": "Centro F"},
    {"remitente": "Sofía",     "origen": "Centro D", "destino": "Centro A"},
    {"remitente": "Daniel",    "origen": "Centro E", "destino": "Centro B"},
    {"remitente": "Paula",     "origen": "Centro F", "destino": "Centro C"},
    {"remitente": "Andrés",    "origen": "Centro A", "destino": "Centro E"},
    {"remitente": "Rosa",      "origen": "Centro B", "destino": "Centro F"},
    {"remitente": "Fernando",  "origen": "Centro C", "destino": "Centro A"},
    {"remitente": "Camila",    "origen": "Centro D", "destino": "Centro B"},
    {"remitente": "Ricardo",   "origen": "Centro E", "destino": "Centro C"},
    {"remitente": "Verónica",  "origen": "Centro F", "destino": "Centro D"},
    {"remitente": "Gabriel",   "origen": "Centro A", "destino": "Centro F"},
    {"remitente": "Marta",     "origen": "Centro B", "destino": "Centro C"},
]
