"""Ensamblaje de la página principal de SIMGEAR CR (solo frontend)."""

import flet as ft

from . import config as C
from . import header, banner, categories, catalog, sidebars, footer
from .carrito import crear_carrito


def assemble() -> ft.Control:
    """Devuelve la raíz visual completa de la tienda."""
    contador, mostrar, agregar = crear_carrito()
    seccion_productos, filtrar = catalog.build_all_products(agregar)

    def actualizar():
        termino = buscador.value or ""
        filtrar(termino, *criterios())
        destino = posicion_resultados if termino.strip() else posicion_catalogo
        if pagina.controls[destino] is not seccion_productos:
            pagina.controls.remove(seccion_productos)
            pagina.controls.insert(destino, seccion_productos)
        pagina.update()

    buscador = header.build_search(actualizar)
    panel, criterios = catalog.build_filters(buscador, actualizar)
    catalog_row = ft.ResponsiveRow(
        [panel, catalog.build_products(agregar), sidebars.build_sidebars()],
        spacing=12,
        run_spacing=12,
    )
    catalog_section = ft.Container(
        content=catalog_row,
        padding=ft.Padding.symmetric(horizontal=24, vertical=8),
    )

    pagina = ft.Column(
        [
            header.build_header(contador, mostrar, buscador),
            header.build_navbar(),
            banner.build_banner(),
            categories.build_categories(),
            catalog_section,
            seccion_productos,
            footer.build_footer(),
        ],
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
    posicion_resultados = 2  # Después del encabezado y la navegación.
    posicion_catalogo = pagina.controls.index(seccion_productos)
    return pagina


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
