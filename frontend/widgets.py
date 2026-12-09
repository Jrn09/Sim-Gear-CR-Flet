"""Widgets visuales reutilizables (sin lógica) para SIMGEAR CR."""

import flet as ft

from . import config as C


def checkered_flag(size: int = 6) -> ft.Control:
    """Bandera de cuadros de carreras dibujada con pequeños contenedores."""
    colors = [C.TEXT, C.BG_PRIMARY]
    rows = []
    for r in range(2):
        cells = [
            ft.Container(width=size, height=size, bgcolor=colors[(r + c) % 2])
            for c in range(4)
        ]
        rows.append(ft.Row(cells, spacing=0))
    return ft.Container(
        content=ft.Column(rows, spacing=0),
        border=ft.Border.all(1, C.BORDER),
        border_radius=3,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )


def country_flag_cr(width: int = 30) -> ft.Control:
    """Bandera de Costa Rica (azul-blanco-rojo-blanco-azul)."""
    stripes = [
        ("#002B7F", 3),
        ("#FFFFFF", 3),
        ("#CE1126", 6),
        ("#FFFFFF", 3),
        ("#002B7F", 3),
    ]
    col = ft.Column(
        [ft.Container(height=h, bgcolor=c, width=width) for c, h in stripes],
        spacing=0,
    )
    return ft.Container(
        content=col,
        width=width,
        height=18,
        border=ft.Border.all(1, C.BORDER),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )


def badge(text: str, color: str) -> ft.Control:
    """Etiqueta pequeña de promoción/popularidad."""
    return ft.Container(
        content=ft.Text(
            text,
            size=11,
            weight=ft.FontWeight.BOLD,
            color=C.TEXT,
            font_family=C.FONT_BODY,
        ),
        bgcolor=color,
        padding=ft.Padding.symmetric(horizontal=8, vertical=3),
        border_radius=C.RADIUS_SM,
    )


def blue_button(text: str, width=None, height: int = 40) -> ft.Control:
    """Botón principal azul eléctrico (solo visual, sin acción)."""
    return ft.Container(
        content=ft.Text(
            text,
            size=14,
            weight=ft.FontWeight.BOLD,
            color=C.TEXT,
            font_family=C.FONT_BODY,
        ),
        bgcolor=C.BLUE,
        width=width,
        height=height,
        alignment=ft.Alignment.CENTER,
        border_radius=C.RADIUS_SM,
        ink=False,
    )


def ghost_button(text: str, width=None, height: int = 40) -> ft.Control:
    """Botón secundario con borde azul (solo visual)."""
    return ft.Container(
        content=ft.Text(
            text,
            size=14,
            weight=ft.FontWeight.BOLD,
            color=C.BLUE_LIGHT,
            font_family=C.FONT_BODY,
        ),
        width=width,
        height=height,
        alignment=ft.Alignment.CENTER,
        border=ft.Border.all(1, C.BLUE),
        border_radius=C.RADIUS_SM,
        ink=False,
    )