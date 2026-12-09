"""Panel de filtros y catálogo de productos destacados (solo visual)."""

import flet as ft

from . import config as C
from . import widgets as W


def _check_row(label: str) -> ft.Control:
    return ft.Row(
        [
            ft.Container(
                width=15,
                height=15,
                border=ft.Border.all(1, C.BORDER),
                border_radius=3,
            ),
            ft.Text(label, size=13, color=C.TEXT_SEC, font_family=C.FONT_BODY),
        ],
        spacing=8,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )


def _filter_group(title: str, items: list) -> ft.Control:
    return ft.Column(
        [ft.Text(title, size=14, weight=ft.FontWeight.BOLD, color=C.TEXT,
                 font_family=C.FONT_BODY)]
        + [_check_row(i) for i in items],
        spacing=8,
    )


def build_filters() -> ft.Control:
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
            ft.Text("Reiniciar", size=12, color=C.BLUE, font_family=C.FONT_BODY),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    price = ft.Column(
        [
            ft.Text("Precio", size=14, weight=ft.FontWeight.BOLD, color=C.TEXT,
                    font_family=C.FONT_BODY),
            ft.Slider(min=0, max=1500, value=750, active_color=C.BLUE,
                      thumb_color=C.BLUE),
            ft.Text("$0 – $1.500", size=13, color=C.TEXT_SEC,
                    font_family=C.FONT_BODY),
        ],
        spacing=6,
    )
    body = ft.Column(
        [
            header,
            _filter_group("Categoría", C.FILTER_CATEGORIES),
            _filter_group("Marca", C.FILTER_BRANDS),
            price,
        ],
        spacing=16,
    )
    return ft.Container(
        content=body,
        bgcolor=C.PANEL_BG,
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        padding=C.CARD_PAD,
        col={"sm": 12, "md": 3, "lg": 2},
    )


def _product_card(p: dict) -> ft.Control:
    image = ft.Container(
        content=ft.Image(src=p["img"], fit=ft.BoxFit.COVER, expand=True),
        height=120,
        border_radius=C.RADIUS_SM,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )
    tag = ft.Container(
        content=W.badge(p["badge"], p["badge_color"]),
        top=8,
        left=8,
    )
    price_row = ft.Row(
        [
            ft.Text(p["price"], size=16, weight=ft.FontWeight.BOLD, color=C.BLUE,
                    font_family=C.FONT_BODY),
        ]
        + (
            [
                ft.Text(
                    p["old"],
                    size=13,
                    color=C.TEXT_DIS,
                    font_family=C.FONT_BODY,
                    style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH),
                )
            ]
            if p["old"]
            else []
        ),
        spacing=8,
    )
    return ft.Container(
        content=ft.Column(
            [
                ft.Stack([image, tag]),
                ft.Text(p["name"], size=15, weight=ft.FontWeight.BOLD,
                        color=C.TEXT, font_family=C.FONT_BODY, max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS),
                ft.Text(p["desc"], size=12, color=C.TEXT_SEC,
                        font_family=C.FONT_BODY, max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS),
                price_row,
                W.blue_button("Agregar al carrito", height=38),
            ],
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        bgcolor=C.CARD_BG,
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        padding=C.CARD_PAD,
        col={"sm": 12, "md": 6, "lg": 3},
    )


def build_products() -> ft.Control:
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
            ft.Text("Ver todos →", size=13, color=C.BLUE, font_family=C.FONT_BODY),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    grid = ft.ResponsiveRow(
        [_product_card(p) for p in C.PRODUCTS], spacing=12, run_spacing=12
    )
    return ft.Column(
        [header, grid],
        spacing=14,
        col={"sm": 12, "md": 9, "lg": 7},
    )