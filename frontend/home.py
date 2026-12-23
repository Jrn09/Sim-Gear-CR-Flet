"""Ensamblaje de la página principal de SIMGEAR CR (solo frontend)."""

import flet as ft

from . import config as C
from . import header, banner, categories, catalog, sidebars, footer
from .carrito import crear_carrito


def assemble() -> ft.Control:
    """Devuelve la raíz visual completa de la tienda."""
    contador, mostrar, agregar = crear_carrito()
    catalog_row = ft.ResponsiveRow(
        [catalog.build_filters(), catalog.build_products(agregar), sidebars.build_sidebars()],
        spacing=12,
        run_spacing=12,
    )
    catalog_section = ft.Container(
        content=catalog_row,
        padding=ft.Padding.symmetric(horizontal=24, vertical=8),
    )
    return ft.Column(
        [
            header.build_header(contador, mostrar),
            header.build_navbar(),
            banner.build_banner(),
            categories.build_categories(),
            catalog_section,
            catalog.build_all_products(agregar),
            footer.build_footer(),
        ],
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )


def build(page: ft.Page) -> None:
    """Configura la página y añade la interfaz."""
    page.title = "SIMGEAR CR — Sim Racing Equipment"
    page.bgcolor = C.BG_PRIMARY
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH
    page.add(assemble())
