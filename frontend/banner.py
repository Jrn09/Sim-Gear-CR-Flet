"""Banner principal (hero) de SIMGEAR CR. Solo visual, sin carrusel funcional."""

import flet as ft

from . import config as C
from . import widgets as W


def _carousel_dots() -> ft.Control:
    dots = []
    for i in range(5):
        active = i == 0
        dots.append(
            ft.Container(
                width=22 if active else 8,
                height=8,
                bgcolor=C.BLUE if active else C.BORDER,
                border_radius=4,
            )
        )
    return ft.Row(dots, spacing=6, alignment=ft.MainAxisAlignment.CENTER)


def _side_image(src: str, top_margin: int = 0) -> ft.Control:
    return ft.Container(
        content=ft.Image(src=src, fit=ft.BoxFit.COVER, expand=True),
        width=150,
        height=185,
        margin=ft.Margin.only(top=top_margin),
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )


def build_banner() -> ft.Control:
    background = ft.Image(
        src=C.IMG["banner_car"],
        height=C.BANNER_H,
        fit=ft.BoxFit.COVER,
        expand=True,
    )
    overlay = ft.Container(
        expand=True,
        gradient=ft.LinearGradient(
            colors=[C.OVERLAY, "#00000000"],
            rotation=0,
        ),
    )

    left = ft.Column(
        [
            ft.Text("Lleva tu simulación", size=40, weight=ft.FontWeight.BOLD,
                    italic=True, color=C.TEXT, font_family=C.FONT_TITLE),
            ft.Text("al siguiente nivel", size=40, weight=ft.FontWeight.BOLD,
                    italic=True, color=C.BLUE, font_family=C.FONT_TITLE),
            ft.Text(
                "Los mejores periféricos de Sim Racing, en un solo lugar.",
                size=14,
                color=C.TEXT_SEC,
                font_family=C.FONT_BODY,
            ),
            W.blue_button("Ver Catálogo →", width=190, height=46),
        ],
        spacing=10,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.START,
    )

    right = ft.Row(
        [_side_image(C.IMG["banner_wheel"]), _side_image(C.IMG["banner_pedals"], 24)],
        spacing=12,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    content = ft.Row(
        [left, right],
        expand=True,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )
    content = ft.Container(
        content=content,
        expand=True,
        padding=ft.Padding.symmetric(horizontal=40, vertical=16),
    )

    accent1 = ft.Container(width=70, height=6, bgcolor=C.BLUE, rotate=0.6,
                           top=30, right=40)
    accent2 = ft.Container(width=40, height=6, bgcolor=C.BLUE_LIGHT, rotate=0.6,
                           top=48, right=120)

    stack = ft.Stack(
        [background, overlay, content, accent1, accent2,
         ft.Container(content=_carousel_dots(), bottom=12, left=0, right=0)],
        height=C.BANNER_H,
    )
    return ft.Container(content=stack, width=None, expand=True)