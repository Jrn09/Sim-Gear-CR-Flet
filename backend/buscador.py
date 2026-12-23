"""Búsqueda de productos independiente de la interfaz."""

import unicodedata


def _normalizar(texto: str) -> str:
    separado = unicodedata.normalize("NFD", texto.strip().casefold())
    return "".join(letra for letra in separado if not unicodedata.combining(letra))


def buscar_productos(catalogo, termino: str) -> list:
    if not isinstance(termino, str):
        raise TypeError("El término de búsqueda debe ser texto.")

    consulta = _normalizar(termino)
    if not consulta:
        return list(catalogo)

    # Las marcas forman parte del nombre en el catálogo actual.
    campos = ("nombre", "categoria", "descripcion")
    return [
        producto for producto in catalogo
        if any(consulta in _normalizar(producto[campo]) for campo in campos)
    ]
