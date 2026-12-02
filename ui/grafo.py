import math
import flet as ft
from constantes import RUTAS, sucursales

ANCHO = 720
ALTO = 580
RADIO_NODO = 28
MARGEN = 70

COLOR_NODO = ft.Colors.PRIMARY
COLOR_NODO_ACTIVO = ft.Colors.TERTIARY
COLOR_BORDE = ft.Colors.PRIMARY_CONTAINER
COLOR_BORDE_ACTIVO = ft.Colors.TERTIARY_CONTAINER
COLOR_ARISTA = ft.Colors.OUTLINE_VARIANT

POSICIONES_RAW = {
    "Centro A": (0.0, 0.0),      # Punta superior
    "Centro B": (-0.55, 0.28),   # Superior izquierda
    "Centro C": (0.55, 0.28),    # Superior derecha
    "Centro D": (-0.55, 0.68),   # Inferior izquierda
    "Centro E": (0.55, 0.68),    # Inferior derecha
    "Centro F": (0.0, 0.96),     # Punta inferior
}


def _posicionar():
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
def GrafoDeSucursales(nodo_seleccionado=None, on_seleccionar_nodo=None):
    pos = _posicionar()

    lineas = []
    etiquetas = []

    for origen, destino, distancia in RUTAS:
        x1, y1 = pos[origen]
        x2, y2 = pos[destino]
        longitud = math.hypot(x2 - x1, y2 - y1)
        angulo = math.atan2(y2 - y1, x2 - x1)
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2

        lineas.append(
            ft.Container(
                width=longitud,
                height=2,
                bgcolor=COLOR_ARISTA,
                left=cx - longitud / 2,
                top=cy - 1,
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
        es_activo = nombre == nodo_seleccionado

        nodos.append(
            ft.Container(
                width=RADIO_NODO * 2,
                height=RADIO_NODO * 2,
                left=x - RADIO_NODO,
                top=y - RADIO_NODO,
                shape=ft.BoxShape.CIRCLE,
                bgcolor=COLOR_NODO_ACTIVO if es_activo else COLOR_NODO,
                border=ft.Border.all(
                    4 if es_activo else 3,
                    COLOR_BORDE_ACTIVO if es_activo else COLOR_BORDE,
                ),
                shadow=ft.BoxShadow(
                    blur_radius=12 if es_activo else 8,
                    color=ft.Colors.with_opacity(
                        0.5 if es_activo else 0.35,
                        COLOR_NODO_ACTIVO if es_activo else COLOR_NODO,
                    ),
                ),
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    inicial,
                    size=20,
                    weight=ft.FontWeight.W_700,
                    color=ft.Colors.ON_TERTIARY if es_activo else ft.Colors.ON_PRIMARY,
                ),
                on_click=lambda _, nombre=nombre: on_seleccionar_nodo(
                    nombre) if on_seleccionar_nodo else None,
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
                    weight=ft.FontWeight.BOLD if es_activo else ft.FontWeight.W_500,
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
