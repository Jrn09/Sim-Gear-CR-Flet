"""Pie de página de SIMGEAR CR. Solo visual."""

import flet as ft

from . import config as C
from . import widgets as W

_SOCIALS = [ft.Icons.FACEBOOK, ft.Icons.CAMERA_ALT,
            ft.Icons.VIDEO_LIBRARY, ft.Icons.CHAT]


def _logo_block() -> ft.Control:
    name = ft.Row(
        [
            ft.Text("SIMGEAR", size=22, weight=ft.FontWeight.BOLD, italic=True,
                    color=C.TEXT, font_family=C.FONT_TITLE),
            ft.Text(" CR", size=22, weight=ft.FontWeight.BOLD, italic=True,
                    color=C.BLUE, font_family=C.FONT_TITLE),
        ],
        spacing=0,
    )
    slogan = ft.Text("SIM RACING EQUIPMENT", size=9, color=C.TEXT_DIS,
                     font_family=C.FONT_BODY, style=ft.TextStyle(letter_spacing=2))
    return ft.Row([W.checkered_flag(6), ft.Column([name, slogan], spacing=0)],
                  spacing=10, vertical_alignment=ft.CrossAxisAlignment.CENTER)


def _links_block() -> ft.Control:
    links = ["Términos y Condiciones", "Política de Privacidad", "Envíos",
             "Devoluciones", "Preguntas Frecuentes"]
    return ft.Row(
        [ft.Text(t, size=13, color=C.TEXT_SEC, font_family=C.FONT_BODY)
         for t in links],
        wrap=True,
        spacing=10,
        run_spacing=6,
    )


def _right_block() -> ft.Control:
    socials = ft.Row(
        [ft.Icon(i, color=C.TEXT_SEC, size=20) for i in _SOCIALS], spacing=10
    )
    country = ft.Row(
        [W.country_flag_cr(28),
         ft.Text("Costa Rica", size=13, color=C.TEXT_SEC, font_family=C.FONT_BODY)],
        spacing=8,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    return ft.Row([socials, country], spacing=20,
                  vertical_alignment=ft.CrossAxisAlignment.CENTER, wrap=True)


def build_footer() -> ft.Control:
    top = ft.ResponsiveRow(
        [
            ft.Container(_logo_block(), col={"lg": 4, "md": 6, "sm": 12}),
            ft.Container(_links_block(), col={"lg": 4, "md": 6, "sm": 12}),
            ft.Container(_right_block(), col={"lg": 4, "md": 12, "sm": 12}),
        ],
        spacing=12,
        run_spacing=16,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    bottom = ft.Row(
        [
            ft.Text("© 2026 SIMGEAR CR. Todos los derechos reservados.",
                    size=12, color=C.TEXT_DIS, font_family=C.FONT_BODY),
            ft.Row(
                [
                    ft.Text("Sim Racing. Pasión sin límites.", size=12,
                            color=C.TEXT_SEC, font_family=C.FONT_BODY),
                    W.checkered_flag(5),
                ],
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        wrap=True,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    return ft.Container(
        content=ft.Column([top, bottom], spacing=16),
        bgcolor=C.BG_SECONDARY,
        border=ft.Border.only(top=ft.BorderSide(1, C.BORDER)),
        padding=ft.Padding.symmetric(horizontal=24, vertical=20),
    )