import flet as ft
from constantes import vistas, sucursales
from sistema import sistema
from ui.tarjetas import ListaDePedidos
from ui.vistas import SelectorDeVistas
from ui.formulario import FormularioPedido
from ui.detalle import PedidoDetalle
from ui.grafo import GrafoDeSucursales


@ft.component
def App():
    vista_actual, set_vista_actual = ft.use_state(vistas[0])
    version, set_version = ft.use_state(0)
    pedido_seleccionado, set_pedido_seleccionado = ft.use_state(None)
    creando_nuevo, set_creando_nuevo = ft.use_state(False)
    nodo_seleccionado, set_nodo_seleccionado = ft.use_state(None)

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
        return PedidoDetalle(
            pedido=pedido_seleccionado,
            on_volver=lambda: set_pedido_seleccionado(None),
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
                    nodo_seleccionado=nodo_seleccionado,
                    on_seleccionar_nodo=set_nodo_seleccionado,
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
