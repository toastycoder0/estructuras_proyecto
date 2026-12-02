import flet as ft
from constantes import valores_de_estatus, vistas, sucursales
from ui.tarjetas import ListaDePedidos
from ui.vistas import SelectorDeVistas
from ui.formulario import FormularioPedido

pedido_ejemplo = {
    "id": 1,
    "remitente": "Jose Antonio",
    "origen": "Nodo A",
    "destino": "Nodo B",
    "estatus": valores_de_estatus[0],
}


@ft.component
def App():
    vista_actual, set_vista_actual = ft.use_state(vistas[0])
    pedidos, set_pedidos = ft.use_state([pedido_ejemplo])
    pedido_seleccionado, set_pedido_seleccionado = ft.use_state(None)
    creando_nuevo, set_creando_nuevo = ft.use_state(False)
    ultimo_id, set_ultimo_id = ft.use_state(1)

    def on_agregar_pedido(pedido_nuevo):
        nuevo_id = ultimo_id + 1
        pedido_completo = {
            "id": nuevo_id,
            **pedido_nuevo,
            "estatus": valores_de_estatus[0],
        }
        set_pedidos([*pedidos, pedido_completo])
        set_ultimo_id(nuevo_id)
        set_creando_nuevo(False)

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

    if pedido_seleccionado is not None:
        return ft.Column(
            expand=True,
            controls=[
                ft.Container(
                    padding=20,
                    content=ft.Column(
                        controls=[
                            ft.Button(
                                "← Volver",
                                bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
                                color=ft.Colors.ON_SURFACE,
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=8),
                                ),
                                on_click=lambda _: set_pedido_seleccionado(
                                    None),
                            ),
                            ft.Text(
                                f"Pedido {pedido_seleccionado['id']}",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ]
                    ),
                )
            ],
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
                                f"Pedidos ({len(pedidos)})",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Button(
                                "Nuevo",
                                icon=ft.Icons.ADD,
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=8),
                                ),
                                on_click=lambda _: set_creando_nuevo(True),
                            ),
                        ],
                    ),
                ),
                ListaDePedidos(
                    pedidos,
                    on_seleccionar=set_pedido_seleccionado,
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
