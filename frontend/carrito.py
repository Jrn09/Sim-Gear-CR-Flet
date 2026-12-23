"""Contador y diálogo del carrito de la sesión actual."""

import flet as ft

from backend import carrito
from . import config as C
from .catalogo import CATALOGO_PRODUCTOS


def colones(importe):
    return f"₡{importe:,.2f}".translate(str.maketrans(",.", ".,"))


def fila_producto(producto, precio, cantidad, subtotal, cambiar):
    def boton(icono, texto, accion, desactivado=False):
        return ft.IconButton(
            icon=icono, tooltip=texto, disabled=desactivado,
            icon_color=C.RED if accion == "eliminar" else C.BLUE,
            on_click=lambda e: cambiar(e.page, producto["id"], accion),
        )

    return ft.Container(
        bgcolor=C.CARD_BG, padding=12, border_radius=C.RADIUS_SM,
        content=ft.Column([
            ft.Row([
                ft.Image(src=producto["imagen"], width=56, height=56, fit=ft.BoxFit.CONTAIN),
                ft.Column([
                    ft.Text(producto["nombre"], color=C.TEXT, weight=ft.FontWeight.BOLD),
                    ft.Text(f"Precio unitario {colones(precio)}", color=C.TEXT_SEC),
                ], expand=True, spacing=4),
            ]),
            ft.Row([
                boton(ft.Icons.REMOVE, "Disminuir", "disminuir", cantidad == 1),
                ft.Text(str(cantidad), color=C.TEXT),
                boton(ft.Icons.ADD, "Aumentar", "aumentar"),
                boton(ft.Icons.DELETE_OUTLINE, "Eliminar", "eliminar"),
            ], spacing=4, wrap=True),
            ft.Text(f"Subtotal {colones(subtotal)}", color=C.TEXT),
        ], tight=True, spacing=4),
    )


def crear_carrito():
    """La página comparte estas acciones entre el encabezado y ambas cuadrículas."""
    cantidades = {}
    contador = ft.Text("0", size=11, weight=ft.FontWeight.BOLD, color=C.TEXT)
    dialogo = None

    def mostrar(page, error=None):
        nonlocal dialogo
        filas, unidades, total = carrito.resumen(cantidades, CATALOGO_PRODUCTOS)
        contador.value = str(unidades)
        controles = [fila_producto(*fila, cambiar) for fila in filas]
        if not controles:
            controles.append(ft.Text("Tu carrito está vacío", color=C.TEXT_SEC))
        if error:
            controles.insert(0, ft.Text(error, color=C.RED))

        abrir = dialogo is None or not dialogo.open
        if abrir:
            dialogo = ft.AlertDialog(
                title=ft.Text("Carrito", font_family=C.FONT_TITLE, color=C.TEXT),
                bgcolor=C.PANEL_BG, scrollable=True,
                actions=[ft.TextButton("Cerrar", on_click=lambda e: e.page.pop_dialog())],
            )
        controles.append(ft.Text(f"Total {colones(total)}", size=20, color=C.BLUE,
                                 weight=ft.FontWeight.BOLD))
        dialogo.content = ft.Column(controles, width=420, tight=True)
        if abrir:
            page.show_dialog(dialogo)
        page.update()

    def cambiar(page, producto_id, accion="agregar"):
        try:
            carrito.cambiar(cantidades, CATALOGO_PRODUCTOS, producto_id, accion)
        except ValueError as error:
            mostrar(page, str(error))
            return
        mostrar(page)

    return contador, mostrar, cambiar
