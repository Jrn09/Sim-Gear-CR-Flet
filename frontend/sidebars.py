"""Banners laterales (accesorios y ayuda) de SIMGEAR CR. Solo visual."""

import flet as ft

from . import config as C
from . import widgets as W


def _accessory_panel() -> ft.Control:
    return ft.Container(
        content=ft.Column(
            [
                ft.Container(
                    content=ft.Image(src=C.IMG["side_headset"],
                                     fit=ft.BoxFit.COVER, expand=True),
                    height=120,
                    border_radius=C.RADIUS_SM,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                ),
                ft.Text("Accesorios que marcan la diferencia", size=16,
                        weight=ft.FontWeight.BOLD, color=C.TEXT,
                        font_family=C.FONT_BODY),
                W.blue_button("Comprar ahora →", height=38),
            ],
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        bgcolor=C.CARD_BG,
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        padding=C.CARD_PAD,
    )


def _help_panel() -> ft.Control:
    return ft.Container(
        content=ft.Column(
            [
                ft.Icon(ft.Icons.HEADSET_MIC, color=C.BLUE, size=56),
                ft.Text("¿Necesitas ayuda?", size=18, weight=ft.FontWeight.BOLD,
                        color=C.TEXT, font_family=C.FONT_TITLE),
                ft.Text("Nuestro equipo está listo para asistirte.", size=13,
                        color=C.TEXT_SEC, font_family=C.FONT_BODY),
                W.blue_button("Contáctanos →", height=38),
            ],
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=C.PANEL_BG,
        border=ft.Border.all(1, C.BORDER),
        border_radius=C.RADIUS,
        padding=C.CARD_PAD,
    )


def build_sidebars() -> ft.Control:
    return ft.Column(
        [_accessory_panel(), _help_panel()],
        spacing=14,
        col={"sm": 12, "md": 12, "lg": 3},
    )