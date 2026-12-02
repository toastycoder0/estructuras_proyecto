import flet as ft


@ft.component
def PedidoTarjeta(pedido, on_seleccionar=None):
    return ft.Card(
        content=ft.Container(
            padding=15,
            on_click=lambda e: on_seleccionar(
                pedido) if on_seleccionar else None,
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(
                                f"Pedido #{pedido['id']}", size=16, weight=ft.FontWeight.BOLD),
                            ft.Chip(label=ft.Text(pedido["estatus"])),
                        ],
                    ),
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.PERSON, size=18),
                            ft.Text(pedido["remitente"]),
                        ],
                    ),
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.LOCAL_SHIPPING, size=18),
                            ft.Text(
                                f"{pedido['origen']}  →  {pedido['destino']}"),
                        ],
                    ),
                ],
            ),
        )
    )


@ft.component
def ListaDePedidos(pedidos, on_seleccionar=None):
    tarjetas = []

    for pedido in pedidos:
        tarjetas.append(
            PedidoTarjeta(
                pedido,
                on_seleccionar=on_seleccionar,
                key=pedido["id"],
            )
        )

    return ft.Container(
        expand=True,
        padding=15,
        content=ft.Column(
            expand=True,
            spacing=10,
            scroll=ft.ScrollMode.AUTO,
            controls=tarjetas,
        ),
    )
