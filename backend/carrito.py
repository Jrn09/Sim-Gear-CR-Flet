"""Operaciones sobre el carrito de una sesión, sin estado global."""

from decimal import Decimal


def buscar_producto(catalogo, producto_id):
    if type(producto_id) is not int:
        return None
    return next((p for p in catalogo if p["id"] == producto_id), None)


def precio_actual(producto):
    precio = producto.get("precio")
    if isinstance(precio, bool) or not isinstance(precio, (int, float, Decimal)):
        raise ValueError("Precio no válido.")
    importe = Decimal(str(precio))
    if not importe.is_finite() or importe < 0:
        raise ValueError("Precio no válido.")
    return importe


def cambiar(carrito, catalogo, producto_id, accion):
    """Cada pulsación agrega o resta una unidad, o quita la fila completa."""
    producto = buscar_producto(catalogo, producto_id)
    if producto is None:
        raise ValueError("Producto no disponible.")
    precio_actual(producto)
    cantidad = carrito.get(producto_id, 0)
    if accion == "agregar" or (accion == "aumentar" and cantidad):
        carrito[producto_id] = cantidad + 1
    elif accion == "disminuir" and cantidad > 1:
        carrito[producto_id] = cantidad - 1
    elif accion == "eliminar" and cantidad:
        del carrito[producto_id]
    else:
        raise ValueError("No se puede realizar esa operación.")


def resumen(carrito, catalogo):
    filas = []
    total = Decimal("0.00")
    for producto_id, cantidad in carrito.items():
        producto = buscar_producto(catalogo, producto_id)
        if producto is None:
            raise ValueError("Producto no disponible.")
        precio = precio_actual(producto)
        subtotal = precio * cantidad
        filas.append((producto, precio, cantidad, subtotal))
        total += subtotal
    return filas, sum(carrito.values()), total
