import flet as ft


@ft.component
def SelectorDeVistas(opciones, seleccionado, set_seleccionado):
    botones = []

    for opcion in opciones:
        esta_activo = opcion == seleccionado

        botones.append(
            ft.Button(
                opcion,
                expand=True,
                bgcolor=ft.Colors.PRIMARY if esta_activo else ft.Colors.SURFACE_CONTAINER_HIGHEST,
                color=ft.Colors.ON_PRIMARY if esta_activo else ft.Colors.ON_SURFACE,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=8),
                ),
                on_click=lambda _, val=opcion: set_seleccionado(val),
            )
        )

    return ft.Row(
        spacing=6,
        controls=botones,
    )
