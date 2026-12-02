import flet as ft


@ft.component
def PedidoDetalle(pedido, on_volver):
    def campo(icono, etiqueta, valor):
        return ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Row(
                    spacing=10,
                    controls=[
                        ft.Icon(icono, size=18),
                        ft.Text(
                            etiqueta,
                            size=16,
                            weight=ft.FontWeight.W_500,
                            color=ft.Colors.ON_SURFACE_VARIANT,
                        ),
                    ],
                ),
                ft.Text(valor, size=16),
            ],
        )

    return ft.Container(
        expand=True,
        padding=20,
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Button(
                    "← Volver",
                    bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
                    color=ft.Colors.ON_SURFACE,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=8),
                    ),
                    on_click=lambda _: on_volver(),
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(
                            f"Pedido {pedido['id']}",
                            size=24,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Chip(label=ft.Text(pedido["estatus"])),
                    ],
                ),
                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            spacing=18,
                            controls=[
                                campo(
                                    ft.Icons.PERSON,
                                    "Remitente",
                                    pedido["remitente"],
                                ),
                                campo(
                                    ft.Icons.LOCAL_SHIPPING,
                                    "Ruta",
                                    f"{pedido['origen']}  →  {pedido['destino']}",
                                ),
                                campo(
                                    ft.Icons.PLACE,
                                    "Origen",
                                    pedido["origen"],
                                ),
                                campo(
                                    ft.Icons.PLACE,
                                    "Destino",
                                    pedido["destino"],
                                ),
                                campo(
                                    ft.Icons.INFO,
                                    "Estatus",
                                    pedido["estatus"],
                                ),
                            ],
                        ),
                    ),
                ),
            ],
        ),
    )