"""Panel de filtros, productos destacados y catálogo completo."""

import flet as ft

from backend import filtros

from . import config as C
from . import catalogo as Cat
from . import widgets as W


ALL_PRODUCTS_KEY = ft.ScrollKey("todos-los-productos")
ALL_PRODUCTS_COL = {"xs": 12, "sm": 6, "md": 4, "lg": 3, "xl": 2.4}


def _casillas(opciones, actualizar):
    return [
        ft.Checkbox(
            label=nombre, value=False, height=20,
            label_style=ft.TextStyle(size=13, color=C.TEXT_SEC, font_family=C.FONT_BODY),
            active_color=C.BLUE, check_color=C.TEXT,
            visual_density=ft.VisualDensity.COMPACT,
            on_change=lambda e: actualizar(),
        )
        for nombre in opciones
    ]


def _filter_group(title: str, items: list) -> ft.Control:
    return ft.Column(
        [ft.Text(title, size=14, weight=ft.FontWeight.BOLD, color=C.TEXT,
                 font_family=C.FONT_BODY)]
        + items,
        spacing=8,
    )


def build_filters(buscador, actualizar):
    categorias = _casillas(filtros.CATEGORIAS, actualizar)
    marcas = _casillas(filtros.OPCIONES_MARCA, actualizar)
    rango = ft.Text(size=13, color=C.TEXT_SEC, font_family=C.FONT_BODY)
    limite = ft.Slider(min=0, max=filtros.PRECIO_MAXIMO, value=filtros.PRECIO_MAXIMO,
                       active_color=C.BLUE, thumb_color=C.BLUE,
                       on_change=lambda e: actualizar())

    def criterios():
        maximo = round(limite.value)
        rango.value = f"₡0 – ₡{maximo:,}".replace(",", ".")
        return (
            [c.label for c in categorias if c.value],
            [c.label for c in marcas if c.value],
            maximo,
        )

    def reiniciar(e):
        for casilla in categorias + marcas:
            casilla.value = False
        limite.value = filtros.PRECIO_MAXIMO
        buscador.value = ""
        actualizar()

    header = ft.Row(
        [
            ft.Row(
                [
                    ft.Icon(ft.Icons.FILTER_LIST, color=C.BLUE, size=20),
                    ft.Text("Filtros", size=20, weight=ft.FontWeight.BOLD,
                            color=C.TEXT, font_family=C.FONT_TITLE),
                ],
                spacing=6,
            ),
            ft.Container(
                content=ft.Text("Reiniciar", size=12, color=C.BLUE, font_family=C.FONT_BODY),
                on_click=reiniciar,
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    price = ft.Column(
        [
            ft.Text("Precio", size=14, weight=ft.FontWeight.BOLD, color=C.TEXT,
                    font_family=C.FONT_BODY),
            limite,
            rango,
        ],
        spacing=6,
    )
    body = ft.Column(
        [
            header,
            _filter_group("Categoría", categorias),
            _filter_group("Marca", marcas),
            price,
        ],
        spacing=16,
    )
    panel = ft.Container(
        content=body,
        bgcolor=C.PANEL_BG,
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        padding=C.CARD_PAD,
        col={"sm": 12, "md": 3, "lg": 2},
    )
    criterios()
    return panel, criterios


def _badge_color(etiqueta: str) -> str:
    """Devuelve el color de la etiqueta según su texto."""
    if not etiqueta:
        return C.BLUE
    e = etiqueta.lower()
    if "oferta" in e or "rebaja" in e:
        return C.RED
    if "nuevo" in e:
        return C.GREEN
    return C.BLUE


def _product_card(p: dict, agregar, col=None) -> ft.Control:
    boton = W.blue_button("Agregar al carrito", height=38)
    boton.on_click = lambda e: agregar(e.page, p["id"])
    image = ft.Container(
        content=ft.Image(
            src=p["imagen"],
            fit=ft.BoxFit.CONTAIN,
            expand=True,
            error_content=ft.Icon(
                ft.Icons.BROKEN_IMAGE, color=C.TEXT_DIS, size=40,
            ),
        ),
        height=120,
        border_radius=C.RADIUS_SM,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )
    tag = ft.Container(
        content=W.badge(p["etiqueta"] or "", _badge_color(p["etiqueta"])),
        top=8,
        left=8,
    )
    price_text = f"₡{p['precio']:,.0f}".replace(",", ".")
    old_text = f"₡{p['precio_anterior']:,.0f}".replace(",", ".") if p["precio_anterior"] else None
    price_row = ft.Row(
        [
            ft.Text(price_text, size=16, weight=ft.FontWeight.BOLD, color=C.BLUE,
                    font_family=C.FONT_BODY),
        ]
        + (
            [
                ft.Text(
                    old_text,
                    size=13,
                    color=C.TEXT_DIS,
                    font_family=C.FONT_BODY,
                    style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH),
                )
            ]
            if old_text
            else []
        ),
        spacing=8,
    )
    return ft.Container(
        content=ft.Column(
            [
                ft.Stack([image, tag]),
                ft.Text(p["nombre"], size=15, weight=ft.FontWeight.BOLD,
                        color=C.TEXT, font_family=C.FONT_BODY, max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS),
                ft.Text(p["descripcion"], size=12, color=C.TEXT_SEC,
                        font_family=C.FONT_BODY, max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS),
                price_row,
                boton,
            ],
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        bgcolor=C.CARD_BG,
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        padding=C.CARD_PAD,
        col=col or {"sm": 12, "md": 6, "lg": 3},
    )


def build_products(agregar) -> ft.Control:
    async def show_all(event):
        await event.page.scroll_to(scroll_key=ALL_PRODUCTS_KEY)

    header = ft.Row(
        [
            ft.Row(
                [
                    ft.Icon(ft.Icons.STAR, color=C.YELLOW, size=20),
                    ft.Text("Productos Destacados", size=22,
                            weight=ft.FontWeight.BOLD, color=C.TEXT,
                            font_family=C.FONT_TITLE),
                ],
                spacing=6,
            ),
            ft.Container(
                content=ft.Text("Ver todos →", size=13, color=C.BLUE, font_family=C.FONT_BODY),
                on_click=show_all,
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    grid = ft.ResponsiveRow(
        [_product_card(p, agregar) for p in Cat.PRODUCTOS_DESTACADOS], spacing=12, run_spacing=12
    )
    return ft.Column(
        [header, grid],
        spacing=14,
        col={"sm": 12, "md": 9, "lg": 7},
    )


def build_all_products(agregar):
    """Devuelve la sección y la función que filtra sus tarjetas."""
    title = ft.Text("Todos los productos", size=22, weight=ft.FontWeight.BOLD,
                    color=C.TEXT, font_family=C.FONT_TITLE)
    tarjetas = {
        p["id"]: _product_card(p, agregar, ALL_PRODUCTS_COL)
        for p in Cat.CATALOGO_PRODUCTOS
    }
    grid = ft.ResponsiveRow(spacing=12, run_spacing=12)
    mensaje = ft.Text("No se encontraron productos", color=C.TEXT_SEC,
                      font_family=C.FONT_BODY)
    seccion = ft.Container(
        key=ALL_PRODUCTS_KEY,
        content=ft.Column([title, grid, mensaje], spacing=14),
        padding=ft.Padding.symmetric(horizontal=24, vertical=16),
    )

    def mostrar_resultados(termino, categorias=(), marcas=(), maximo=filtros.PRECIO_MAXIMO):
        productos = filtros.filtrar_productos(
            Cat.CATALOGO_PRODUCTOS, termino, categorias, marcas, maximo
        )
        activo = termino.strip() or categorias or marcas or maximo < filtros.PRECIO_MAXIMO
        titulo = "Resultados de búsqueda" if activo else "Todos los productos"
        title.value = f"{titulo} ({len(productos)})"
        grid.controls = [tarjetas[p["id"]] for p in productos]
        grid.visible = bool(productos)
        mensaje.visible = not productos

    mostrar_resultados("")
    return seccion, mostrar_resultados
