"""Fila de tarjetas de categorías de SIMGEAR CR (solo visual)."""

import flet as ft

from . import config as C


def _category_card(name: str, img: str) -> ft.Control:
    return ft.Container(
        content=ft.Column(
            [
                ft.Container(
                    content=ft.Image(src=img, fit=ft.BoxFit.COVER, expand=True),
                    height=92,
                    border_radius=C.RADIUS_SM,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                ),
                ft.Text(
                    name,
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color=C.TEXT,
                    font_family=C.FONT_BODY,
                ),
            ],
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=C.CARD_BG,
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        padding=C.CARD_PAD,
        col={"sm": 6, "md": 4, "lg": 2},
    )


def build_categories() -> ft.Control:
    cards = [_category_card(name, img) for name, img in C.CATEGORIES]
    grid = ft.ResponsiveRow(cards, spacing=12, run_spacing=12)
    return ft.Container(
        content=grid,
        padding=ft.Padding.symmetric(horizontal=24, vertical=20),
    )