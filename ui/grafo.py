import math
import flet as ft
from constantes import RUTAS, sucursales

ANCHO = 720
ALTO = 580
RADIO_NODO = 28
MARGEN = 70

COLOR_NODO = ft.Colors.PRIMARY
COLOR_NODO_DESTACADO = ft.Colors.TERTIARY
COLOR_BORDE = ft.Colors.PRIMARY_CONTAINER
COLOR_BORDE_DESTACADO = ft.Colors.TERTIARY_CONTAINER
COLOR_ARISTA = ft.Colors.OUTLINE_VARIANT
COLOR_ARISTA_DESTACADA = ft.Colors.PRIMARY

POSICIONES_RAW = {
    "Centro A": (0.0, 0.0),
    "Centro B": (-0.55, 0.28),
    "Centro C": (0.55, 0.28),
    "Centro D": (-0.55, 0.68),
    "Centro E": (0.55, 0.68),
    "Centro F": (0.0, 0.96),
}


def posicionar():
    ys = [v[1] for v in POSICIONES_RAW.values()]
    cy = (max(ys) + min(ys)) / 2
    ancho_util = ANCHO - 2 * MARGEN
    alto_util = ALTO - 2 * MARGEN
    escala_x = ancho_util / 1.1
    escala_y = alto_util / (max(ys) - min(ys))
    mapeo = {}
    for nombre in sucursales:
        x, y = POSICIONES_RAW[nombre]
        px = x * escala_x + ANCHO / 2
        py = (y - cy) * escala_y + ALTO / 2
        mapeo[nombre] = (float(px), float(py))
    return mapeo


@ft.component
def GrafoDeSucursales(on_seleccionar_nodo=None, pedidos_por_nodo=None,
                      ruta_destacada=None):
    pos = posicionar()

    posicion_de = {nombre: idx for idx, nombre in enumerate(ruta_destacada or [])}
    aristas_activas = set()
    for i in range(1, len(ruta_destacada or [])):
        a = ruta_destacada[i - 1]
        b = ruta_destacada[i]
        aristas_activas.add((min(a, b), max(a, b)))

    lineas = []
    etiquetas = []

    for origen, destino, distancia in RUTAS:
        x1, y1 = pos[origen]
        x2, y2 = pos[destino]
        longitud = math.hypot(x2 - x1, y2 - y1)
        angulo = math.atan2(y2 - y1, x2 - x1)
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2
        activa = (min(origen, destino), max(origen, destino)) in aristas_activas

        lineas.append(
            ft.Container(
                width=longitud,
                height=4 if activa else 2,
                bgcolor=COLOR_ARISTA_DESTACADA if activa else COLOR_ARISTA,
                left=cx - longitud / 2,
                top=cy - (2 if activa else 1),
                rotate=angulo,
            )
        )
        etiquetas.append(
            ft.Container(
                width=46,
                height=20,
                left=cx - 23,
                top=cy - 10,
                border_radius=10,
                bgcolor=ft.Colors.SURFACE,
                border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT),
                shadow=ft.BoxShadow(
                    blur_radius=4,
                    color=ft.Colors.with_opacity(0.3, ft.Colors.BLACK),
                ),
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    f"{distancia}",
                    size=11,
                    color=ft.Colors.ON_SURFACE,
                    text_align=ft.TextAlign.CENTER,
                ),
            )
        )

    nodos = []
    for nombre in sucursales:
        x, y = pos[nombre]
        inicial = nombre.split()[-1][0] if nombre.split() else nombre
        es_destacado = nombre in posicion_de
        conteo = 0
        if pedidos_por_nodo and nombre in pedidos_por_nodo:
            conteo = len(pedidos_por_nodo[nombre])

        nodos.append(
            ft.Container(
                width=RADIO_NODO * 2,
                height=RADIO_NODO * 2,
                left=x - RADIO_NODO,
                top=y - RADIO_NODO,
                shape=ft.BoxShape.CIRCLE,
                bgcolor=COLOR_NODO_DESTACADO if es_destacado else COLOR_NODO,
                border=ft.Border.all(
                    4 if es_destacado else 3,
                    COLOR_BORDE_DESTACADO if es_destacado else COLOR_BORDE,
                ),
                shadow=ft.BoxShadow(
                    blur_radius=12 if es_destacado else 8,
                    color=ft.Colors.with_opacity(
                        0.5 if es_destacado else 0.35,
                        COLOR_NODO_DESTACADO if es_destacado else COLOR_NODO,
                    ),
                ),
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    inicial,
                    size=20,
                    weight=ft.FontWeight.W_700,
                    color=ft.Colors.ON_TERTIARY if es_destacado else ft.Colors.ON_PRIMARY,
                ),
                on_click=lambda _, nombre=nombre: on_seleccionar_nodo(
                    nombre) if on_seleccionar_nodo else None,
            )
        )
        if conteo:
            nodos.append(
                ft.Container(
                    width=22,
                    height=22,
                    left=x + RADIO_NODO - 8,
                    top=y - RADIO_NODO - 8,
                    shape=ft.BoxShape.CIRCLE,
                    bgcolor=ft.Colors.ERROR_CONTAINER,
                    border=ft.Border.all(2, ft.Colors.SURFACE),
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text(
                        str(conteo),
                        size=12,
                        weight=ft.FontWeight.W_700,
                        color=ft.Colors.ON_ERROR_CONTAINER,
                    ),
                )
            )
        nodos.append(
            ft.Container(
                width=140,
                left=x - 70,
                top=y + RADIO_NODO + 4,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    nombre,
                    size=12,
                    weight=ft.FontWeight.BOLD if es_destacado else ft.FontWeight.W_500,
                    color=ft.Colors.ON_SURFACE,
                    text_align=ft.TextAlign.CENTER,
                ),
            )
        )

    return ft.Container(
        padding=20,
        alignment=ft.Alignment.CENTER,
        content=ft.Stack(
            width=ANCHO,
            height=ALTO,
            controls=[*lineas, *etiquetas, *nodos],
        ),
    )


@ft.component
def ContenidoArbolNodo(nombre, pedidos, recorridos, on_mover_pedido=None,
                       on_completar_pedido=None, on_ver_detalle=None, raiz=None):
    filas = []
    if pedidos:
        for pedido in pedidos:
            en_destino = pedido["estatus"] == "Listo en Destino"
            boton = ft.Button(
                "Completar",
                bgcolor=ft.Colors.PRIMARY,
                color=ft.Colors.ON_PRIMARY,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=8),
                ),
                on_click=lambda _, pid=pedido['id']:
                on_completar_pedido(pid) if on_completar_pedido else None,
            ) if en_destino else ft.Button(
                "Mover → destino",
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=8),
                ),
                on_click=lambda _, pid=pedido['id']:
                on_mover_pedido(pid) if on_mover_pedido else None,
            )
            filas.append(
                ft.Container(
                    padding=10,
                    border_radius=8,
                    border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT),
                    on_click=lambda _, pid=pedido['id']:
                    on_ver_detalle(pid) if on_ver_detalle else None,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        controls=[
                            ft.Column(
                                spacing=2,
                                expand=True,
                                controls=[
                                    ft.Text(
                                        f"Pedido #{pedido['id']} · {pedido['remitente']}",
                                        size=13,
                                        weight=ft.FontWeight.W_600,
                                    ),
                                    ft.Text(
                                        f"{pedido['origen']} → {pedido['destino']} · "
                                        f"{pedido['estatus']}",
                                        size=12,
                                        color=ft.Colors.ON_SURFACE_VARIANT,
                                    ),
                                ],
                            ),
                            boton,
                        ],
                    ),
                )
            )
    else:
        filas.append(
            ft.Text(
                "No hay pedidos en este nodo",
                size=13,
                color=ft.Colors.ON_SURFACE_VARIANT,
            )
        )

    def mostrar_recorrido(titulo, claves):
        texto = ", ".join(str(c) for c in claves) if claves else "vacío"
        return ft.Column(
            spacing=2,
            controls=[
                ft.Text(titulo, size=13, weight=ft.FontWeight.W_600),
                ft.Text(
                    texto,
                    size=13,
                    color=ft.Colors.ON_SURFACE_VARIANT,
                ),
            ],
        )

    recorridos_filas = []
    if recorridos:
        recorridos_filas = [
            mostrar_recorrido("Inorden", recorridos.get("inorden", [])),
            mostrar_recorrido("Preorden", recorridos.get("preorden", [])),
            mostrar_recorrido("Postorden", recorridos.get("postorden", [])),
        ]
    else:
        recorridos_filas = [
            ft.Text(
                "Sin árbol",
                size=13,
                color=ft.Colors.ON_SURFACE_VARIANT,
            )
        ]

    columna_pedidos = ft.Column(
        spacing=10,
        expand=3,
        controls=[
            ft.Text("Pedidos", size=15, weight=ft.FontWeight.BOLD),
            *filas,
        ],
    )

    columna_recorridos = ft.Column(
        spacing=12,
        expand=2,
        controls=[
            ft.Text("Recorridos del árbol", size=15,
                    weight=ft.FontWeight.BOLD),
            *recorridos_filas,
        ],
    )

    return ft.Container(
        width=640,
        content=ft.Column(
            tight=True,
            spacing=15,
            controls=[
                ft.Text(
                    f"Árbol de {nombre}",
                    size=16,
                    weight=ft.FontWeight.BOLD,
                ),
                ArbolVisual(raiz),
                ft.Divider(),
                ft.Row(
                    spacing=24,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        columna_pedidos,
                        columna_recorridos,
                    ],
                ),
            ],
        ),
    )


ANCHO_ARBOL = 620
ALTO_ARBOL = 260
RADIO_ARBOL = 18
SEP_X = 40
SEP_Y = 44


def _recorrer_arbol(nodo, profundidad, indices, posiciones):
    if nodo is None:
        return
    _recorrer_arbol(nodo.izquierdo, profundidad + 1, indices, posiciones)
    clave = indices[0]
    indices[0] += 1
    posiciones[nodo] = (clave, profundidad)
    _recorrer_arbol(nodo.derecho, profundidad + 1, indices, posiciones)


@ft.component
def ArbolVisual(nodo):
    if nodo is None:
        return ft.Text(
            "Árbol vacío",
            size=13,
            color=ft.Colors.ON_SURFACE_VARIANT,
        )

    indices = [0]
    posiciones = {}
    _recorrer_arbol(nodo, 0, indices, posiciones)

    max_profundidad = max(p for _, p in posiciones.values())
    max_indice = len(posiciones) - 1

    ancho_total = max_indice * SEP_X + RADIO_ARBOL * 2
    alto_total = max_profundidad * SEP_Y + RADIO_ARBOL * 2 + 40

    escala = 1.0
    if ancho_total > ANCHO_ARBOL and ancho_total > 0:
        escala = ANCHO_ARBOL / ancho_total
    ancho_uso = ancho_total * escala

    def px_de(posicion):
        cl, prof = posicion
        x = (cl - max_indice / 2) * SEP_X * escala + ancho_uso / 2
        y = prof * SEP_Y + RADIO_ARBOL + 12
        return x, y

    lineas_arbol = []
    nodos_arbol = []

    for nodo_arbol_item, posicion in posiciones.items():
        x, y = px_de(posicion)
        clave = nodo_arbol_item.dato["id"] if isinstance(
            nodo_arbol_item.dato, dict) else nodo_arbol_item.dato
        if nodo_arbol_item.izquierdo is not None:
            xi, yi = px_de(posiciones[nodo_arbol_item.izquierdo])
            longitud = math.hypot(xi - x, yi - y)
            angulo = math.atan2(yi - y, xi - x)
            cx = (x + xi) / 2
            cy = (y + yi) / 2
            lineas_arbol.append(
                ft.Container(
                    width=longitud,
                    height=2,
                    bgcolor=COLOR_ARISTA,
                    left=cx - longitud / 2,
                    top=cy - 1,
                    rotate=angulo,
                )
            )
        if nodo_arbol_item.derecho is not None:
            xd, yd = px_de(posiciones[nodo_arbol_item.derecho])
            longitud = math.hypot(xd - x, yd - y)
            angulo = math.atan2(yd - y, xd - x)
            cx = (x + xd) / 2
            cy = (y + yd) / 2
            lineas_arbol.append(
                ft.Container(
                    width=longitud,
                    height=2,
                    bgcolor=COLOR_ARISTA,
                    left=cx - longitud / 2,
                    top=cy - 1,
                    rotate=angulo,
                )
            )
        nodos_arbol.append(
            ft.Container(
                width=RADIO_ARBOL * 2,
                height=RADIO_ARBOL * 2,
                left=x - RADIO_ARBOL,
                top=y - RADIO_ARBOL,
                shape=ft.BoxShape.CIRCLE,
                bgcolor=COLOR_NODO,
                border=ft.Border.all(2, COLOR_BORDE),
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    str(clave),
                    size=13,
                    weight=ft.FontWeight.W_700,
                    color=ft.Colors.ON_PRIMARY,
                ),
            )
        )

    return ft.Container(
        width=min(ancho_total, ANCHO_ARBOL),
        height=alto_total,
        alignment=ft.Alignment.CENTER,
        content=ft.Stack(
            width=min(ancho_total, ANCHO_ARBOL),
            height=alto_total,
            controls=[*lineas_arbol, *nodos_arbol],
        ),
    )
