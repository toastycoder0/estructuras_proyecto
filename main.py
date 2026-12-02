import flet as ft
from constantes import vistas, sucursales
from sistema import sistema
from ui.tarjetas import ListaDePedidos
from ui.vistas import SelectorDeVistas
from ui.formulario import FormularioPedido
from ui.detalle import PedidoDetalle
from ui.grafo import GrafoDeSucursales, ContenidoArbolNodo


def ui_tarjeta_historial(pedido, on_click=None):
    return ft.Card(
        content=ft.Container(
            padding=15,
            on_click=lambda _: on_click(pedido) if on_click else None,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Column(
                        spacing=2,
                        expand=True,
                        controls=[
                            ft.Text(
                                f"Pedido #{pedido['id']} · {pedido['remitente']}",
                                size=14,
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
                    ft.Icon(ft.Icons.CHECK_CIRCLE, color=ft.Colors.PRIMARY),
                ],
            ),
        ),
    )


@ft.component
def App():
    vista_actual, set_vista_actual = ft.use_state(vistas[0])
    version, set_version = ft.use_state(0)
    pedido_seleccionado, set_pedido_seleccionado = ft.use_state(None)
    creando_nuevo, set_creando_nuevo = ft.use_state(False)
    nodo_seleccionado, set_nodo_seleccionado = ft.use_state(None)
    abrir_modal, set_abrir_modal = ft.use_state(False)

    def on_agregar_pedido(pedido_nuevo):
        sistema.crear_pedido(
            pedido_nuevo["remitente"],
            pedido_nuevo["origen"],
            pedido_nuevo["destino"],
        )
        set_version(version + 1)
        set_creando_nuevo(False)

    def on_procesar_siguiente():
        sistema.procesar_pedido()
        set_version(version + 1)

    def on_mover_pedido(pedido_id):
        sistema.mover_pedido(pedido_id)
        set_abrir_modal(False)
        set_version(version + 1)

    def on_completar_pedido(pedido_id):
        pedido = sistema.buscar_por_id(pedido_id)
        if pedido:
            sistema.completar_pedido(pedido)
            set_abrir_modal(False)
            set_version(version + 1)

    def on_ver_detalle(pedido_id):
        pedido = sistema.buscar_por_id(pedido_id)
        if pedido:
            set_abrir_modal(False)
            set_pedido_seleccionado(pedido)

    def on_seleccionar_nodo(nombre):
        set_nodo_seleccionado(nombre)
        set_abrir_modal(True)

    dialog = None
    if vista_actual == vistas[1] and abrir_modal and nodo_seleccionado:
        arbol = sistema.grafo.nodos[nodo_seleccionado].arbol
        dialog = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text(f"Árbol de {nodo_seleccionado}"),
            inset_padding=ft.Padding.symmetric(vertical=24, horizontal=40),
            content=ContenidoArbolNodo(
                nombre=nodo_seleccionado,
                pedidos=sistema.pedidos_en_nodo(nodo_seleccionado),
                recorridos={
                    "inorden": arbol.inorden(),
                    "preorden": arbol.preorden(),
                    "postorden": arbol.postorden(),
                },
                raiz=arbol.raiz,
                on_mover_pedido=on_mover_pedido,
                on_completar_pedido=on_completar_pedido,
                on_ver_detalle=on_ver_detalle,
            ),
            actions=[
                ft.Button(
                    "Cerrar",
                    bgcolor=ft.Colors.PRIMARY,
                    color=ft.Colors.ON_PRIMARY,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=8),
                    ),
                    on_click=lambda _: set_abrir_modal(False),
                )
            ],
        )
    ft.use_dialog(dialog)

    if creando_nuevo:
        return ft.Column(
            expand=True,
            controls=[
                FormularioPedido(
                    on_crear_pedido=on_agregar_pedido,
                    on_volver=lambda: set_creando_nuevo(False),
                    sucursales=sucursales,
                )
            ],
        )

    pedidos_pendientes = sistema.listar_pendientes()

    if pedido_seleccionado is not None:
        ruta_pedido, distancia_pedido = sistema.grafo.dijkstra(
            pedido_seleccionado["origen"], pedido_seleccionado["destino"]
        )
        return PedidoDetalle(
            pedido=pedido_seleccionado,
            on_volver=lambda: set_pedido_seleccionado(None),
            ruta=ruta_pedido,
            distancia=distancia_pedido,
        )

    if vista_actual == vistas[0]:
        return ft.Column(
            expand=True,
            controls=[
                SelectorDeVistas(
                    opciones=vistas,
                    seleccionado=vista_actual,
                    set_seleccionado=set_vista_actual,
                ),
                ft.Container(
                    padding=ft.Padding.only(left=15, right=15, top=15),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(
                                f"Pedidos pendientes ({len(pedidos_pendientes)})",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Button(
                                        "Procesar siguiente",
                                        icon=ft.Icons.PLAY_ARROW,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(
                                                radius=8),
                                        ),
                                        on_click=on_procesar_siguiente,
                                    ),
                                    ft.Button(
                                        "Nuevo",
                                        icon=ft.Icons.ADD,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(
                                                radius=8),
                                        ),
                                        on_click=lambda _: set_creando_nuevo(
                                            True),
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),
                ListaDePedidos(
                    pedidos_pendientes,
                    on_seleccionar=set_pedido_seleccionado,
                ),
            ],
        )

    if vista_actual == vistas[1]:
        pedidos_por_nodo = {
            s: sistema.pedidos_en_nodo(s) for s in sucursales
        }

        return ft.Column(
            expand=True,
            controls=[
                SelectorDeVistas(
                    opciones=vistas,
                    seleccionado=vista_actual,
                    set_seleccionado=set_vista_actual,
                ),
                ft.Container(
                    padding=ft.Padding.only(left=15, right=15, top=5),
                    content=ft.Text(
                        f"Nodo seleccionado: {nodo_seleccionado}"
                        if nodo_seleccionado else "Selecciona un nodo",
                        size=16,
                        weight=ft.FontWeight.W_500,
                    ),
                ),
                GrafoDeSucursales(
                    on_seleccionar_nodo=on_seleccionar_nodo,
                    pedidos_por_nodo=pedidos_por_nodo,
                ),
            ],
        )

    if vista_actual == vistas[2]:
        historial = sistema.historial.listar()
        historial_tarjetas = []
        for pedido in historial:
            historial_tarjetas.append(
                ui_tarjeta_historial(
                    pedido,
                    on_click=lambda _, p=pedido: set_pedido_seleccionado(p),
                )
            )
        if not historial_tarjetas:
            historial_tarjetas.append(
                ft.Text(
                    "Aún no hay pedidos entregados",
                    size=14,
                    color=ft.Colors.ON_SURFACE_VARIANT,
                )
            )
        return ft.Column(
            expand=True,
            controls=[
                SelectorDeVistas(
                    opciones=vistas,
                    seleccionado=vista_actual,
                    set_seleccionado=set_vista_actual,
                ),
                ft.Container(
                    padding=ft.Padding.only(left=15, right=15, top=15),
                    content=ft.Text(
                        f"Historial ({len(historial)})",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                    ),
                ),
                ft.Container(
                    padding=15,
                    content=ft.Column(
                        spacing=10,
                        controls=historial_tarjetas,
                    ),
                ),
            ],
        )

    return ft.Column(
        expand=True,
        controls=[
            SelectorDeVistas(
                opciones=vistas,
                seleccionado=vista_actual,
                set_seleccionado=set_vista_actual,
            ),
            ft.Container(
                padding=20,
                content=ft.Text(f"Vista actual: {vista_actual}", size=20),
            ),
        ],
    )


def main(page: ft.Page):
    page.title = "Sistema de Gestión"
    page.render(App)


ft.run(main)
