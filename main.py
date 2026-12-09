"""Punto de entrada de Tech Store / SIMGEAR CR.

Aplicación web de interfaz (solo frontend) construida con Flet.
Ejecutar con:  python main.py
"""

import flet as ft

from frontend import config as C
from frontend import home


def main(page: ft.Page) -> None:
    # Registrar fuentes personalizadas (rutas relativas a assets/).
    page.fonts = {
        C.FONT_BODY: "fonts/Montserrat.ttf",
        C.FONT_TITLE: "fonts/Rajdhani-Bold.ttf",
        C.FONT_TITLE_MED: "fonts/Rajdhani-SemiBold.ttf",
        C.FONT_TITLE_REG: "fonts/Rajdhani-Medium.ttf",
    }
    # Tema base.
    page.theme = ft.Theme(font_family=C.FONT_BODY)
    home.build(page)


ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")