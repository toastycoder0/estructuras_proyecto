import flet as ft


@ft.component
def FormularioPedido(on_crear_pedido, on_volver, sucursales):
    remitente, set_remitente = ft.use_state("")
    origen, set_origen = ft.use_state(sucursales[0] if sucursales else "")
    destino, set_destino = ft.use_state(
        sucursales[1] if len(sucursales) > 1 else "")
    error, set_error = ft.use_state(None)

    opciones_sucursales = [ft.dropdown.Option(s) for s in sucursales]

    def guardar(e):
        if not remitente.strip():
            set_error("El remitente es obligatorio")
            return

        nuevo_pedido = {
            "remitente": remitente.strip(),
            "origen": origen,
            "destino": destino,
        }
        on_crear_pedido(nuevo_pedido)

    estilo_boton = ft.ButtonStyle(
        shape=ft.RoundedRectangleBorder(radius=8),
    )

    return ft.Container(
        expand=True,
        padding=20,
        content=ft.Column(
            spacing=15,
            controls=[
                ft.Button(
                    "← Volver",
                    bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
                    color=ft.Colors.ON_SURFACE,
                    style=estilo_boton,
                    on_click=lambda _: on_volver(),
                ),
                ft.Text("Nuevo Pedido", size=24, weight=ft.FontWeight.BOLD),
                ft.TextField(
                    label="Remitente",
                    value=remitente,
                    error=error,
                    on_change=lambda e: set_remitente(e.control.value),
                ),
                ft.Dropdown(
                    label="Origen",
                    value=origen,
                    options=opciones_sucursales,
                    on_select=lambda e: set_origen(e.control.value),
                ),
                ft.Dropdown(
                    label="Destino",
                    value=destino,
                    options=opciones_sucursales,
                    on_select=lambda e: set_destino(e.control.value),
                ),
                ft.Button(
                    "Guardar Pedido",
                    bgcolor=ft.Colors.PRIMARY,
                    color=ft.Colors.ON_PRIMARY,
                    style=estilo_boton,
                    on_click=guardar,
                ),
            ],
        ),
    )
