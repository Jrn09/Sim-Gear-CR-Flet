"""Encabezado superior y barra de navegación de SIMGEAR CR."""

import flet as ft

from . import config as C
from . import widgets as W

_NAV_ICONS = {
    "home": ft.Icons.HOME,
    "grid": ft.Icons.GRID_VIEW,
    "new": ft.Icons.NEW_RELEASES,
    "info": ft.Icons.INFO,
    "mail": ft.Icons.MAIL,
}


def _logo() -> ft.Control:
    name = ft.Row(
        [
            ft.Text("SIMGEAR", size=26, weight=ft.FontWeight.BOLD,
                    italic=True, color=C.TEXT, font_family=C.FONT_TITLE),
            ft.Text(" CR", size=26, weight=ft.FontWeight.BOLD,
                    italic=True, color=C.BLUE, font_family=C.FONT_TITLE),
        ],
        spacing=0,
    )
    slogan = ft.Text(
        "SIM RACING EQUIPMENT",
        size=9,
        color=C.TEXT_DIS,
        font_family=C.FONT_BODY,
        style=ft.TextStyle(letter_spacing=2),
    )
    return ft.Row(
        [W.checkered_flag(7), ft.Column([name, slogan], spacing=0)],
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )


def build_search(buscar) -> ft.TextField:
    return ft.TextField(
        hint_text="Buscar productos...",
        on_change=lambda e: buscar(),
        height=44,
        bgcolor=C.SEARCH_BG,
        border_radius=22,
        border=ft.Border.all(0, C.SEARCH_BG),
        focused_border_color=C.BLUE,
        text_size=14,
        text_style=ft.TextStyle(color="#0B0F14", font_family=C.FONT_BODY),
        hint_style=ft.TextStyle(color=C.TEXT_DIS, font_family=C.FONT_BODY),
        content_padding=ft.Padding.symmetric(horizontal=16, vertical=0),
        suffix_icon=ft.Icons.SEARCH,
        expand=True,
    )


def _account() -> ft.Control:
    return ft.Row(
        [
            ft.Icon(ft.Icons.PERSON, color=C.TEXT, size=22),
            ft.Text("Mi Cuenta", size=13, color=C.TEXT, font_family=C.FONT_BODY),
            ft.Icon(ft.Icons.EXPAND_MORE, color=C.TEXT_SEC, size=16),
        ],
        spacing=4,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )


def _cart(contador, mostrar) -> ft.Control:
    counter = ft.Container(
        content=contador,
        padding=ft.Padding.symmetric(horizontal=6),
        height=18,
        bgcolor=C.RED,
        border_radius=9,
        alignment=ft.Alignment.CENTER,
    )
    fila = ft.Row(
        [
            ft.Icon(ft.Icons.SHOPPING_CART, color=C.TEXT, size=24),
            ft.Text("Carrito", size=13, color=C.TEXT, font_family=C.FONT_BODY),
            counter,
        ],
        spacing=6,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    return ft.Container(content=fila, on_click=lambda e: mostrar(e.page))


def build_header(contador, mostrar, buscador) -> ft.Control:
    left = ft.Container(content=_logo(), col={"sm": 6, "md": 3, "lg": 3})
    center = ft.Container(content=buscador, col={"sm": 12, "md": 6, "lg": 6})
    right = ft.Container(
        content=ft.Row([_account(), _cart(contador, mostrar)], spacing=20),
        col={"sm": 6, "md": 3, "lg": 3},
    )
    body = ft.ResponsiveRow(
        [left, center, right],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
    return ft.Container(
        content=body,
        height=C.HEADER_H,
        bgcolor=C.BG_PRIMARY,
        padding=ft.Padding.symmetric(horizontal=24, vertical=10),
    )


def _nav_item(label: str, icon_key: str, active: bool) -> ft.Control:
    if active:
        return W.blue_button(label, width=110, height=34)
    return ft.Container(
        content=ft.Row(
            [
                ft.Icon(_NAV_ICONS[icon_key], color=C.TEXT_SEC, size=18),
                ft.Text(label, size=14, color=C.TEXT_SEC, font_family=C.FONT_BODY),
            ],
            spacing=6,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.symmetric(horizontal=12, vertical=6),
        border_radius=C.RADIUS_SM,
        ink=False,
    )


def build_navbar() -> ft.Control:
    items = [
        _nav_item(label, key, active=(label == "Inicio"))
        for label, key in C.NAV_ITEMS
    ]
    return ft.Container(
        content=ft.Row(items, spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        height=C.NAV_H,
        bgcolor=C.BG_SECONDARY,
        padding=ft.Padding.symmetric(horizontal=24, vertical=5),
    )
