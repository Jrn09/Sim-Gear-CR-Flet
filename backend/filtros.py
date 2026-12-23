"""Criterios del catálogo, independientes de la interfaz."""

from .buscador import buscar_productos


CATEGORIAS = ("Volantes", "Pedales", "Shifters", "Cockpits", "Accesorios")
MARCAS = ("Logitech", "Fanatec", "Thrustmaster", "Moza")
OPCIONES_MARCA = (*MARCAS, "Otros")
PRECIO_MAXIMO = 1_000_000


def _marca(producto):
    # El catálogo actual incluye la marca dentro del nombre.
    palabras = producto["nombre"].casefold().split()
    return next((marca for marca in MARCAS if marca.casefold() in palabras), "Otros")


def filtrar_productos(catalogo, termino="", categorias=(), marcas=(),
                      precio_maximo=PRECIO_MAXIMO):
    if type(precio_maximo) not in (int, float) or not 0 <= precio_maximo <= PRECIO_MAXIMO:
        raise ValueError("Precio máximo fuera del rango permitido.")
    for seleccion, opciones in ((categorias, CATEGORIAS), (marcas, OPCIONES_MARCA)):
        if not isinstance(seleccion, (list, tuple, set, frozenset)) or any(
            valor not in opciones for valor in seleccion
        ):
            raise ValueError("Selección de filtros no válida.")

    return [
        p for p in buscar_productos(catalogo, termino)
        if (not categorias or p["categoria"] in categorias)
        and (not marcas or _marca(p) in marcas)
        and p["precio"] <= precio_maximo
    ]
