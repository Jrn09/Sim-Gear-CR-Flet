"""Catálogo temporal de productos de SIMGEAR CR.

Este archivo centraliza los datos de los productos para facilitar su
modificación manual sin tocar la interfaz. Posteriormente será sustituido
por una fuente de datos conectada con SQLite.

Cada producto es un diccionario con las siguientes claves:
- id: identificador único.
- nombre: nombre del producto.
- categoria: categoría correspondiente.
- descripcion: descripción breve del producto.
- precio: precio actual (valor numérico).
- precio_anterior: precio anterior o None.
- descuento: porcentaje de descuento o None.
- etiqueta: etiqueta comercial o None.
- destacado: valor booleano (solo los primeros cinco son True).
- imagen: ruta relativa de la imagen (desde assets/).

Para modificar un producto, edita directamente el valor de la clave
correspondiente en este archivo.
"""

CATALOGO_PRODUCTOS = [
    {
        "id": 1,
        "nombre": "Logitech G923",
        "categoria": "Volantes",
        "descripcion": "Volante para Sim Racing",
        "precio": 123000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "¡Nuevo!",
        "destacado": True,
        "imagen": "images/products/logitech_g923_transparente.png",
    },
    {
        "id": 2,
        "nombre": "Fanatec CSL Pedals",
        "categoria": "Pedales",
        "descripcion": "Pedales de alto rendimiento",
        "precio": 123000,
        "precio_anterior": 149000,
        "descuento": 17,
        "etiqueta": "Oferta",
        "destacado": True,
        "imagen": "images/products/fanatec_csl_pedals_transparente.png",
    },
    {
        "id": 3,
        "nombre": "Thrustmaster TH8S",
        "categoria": "Shifters",
        "descripcion": "Shifter 8 velocidades",
        "precio": 25000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Más vendido",
        "destacado": True,
        "imagen": "images/products/thrustmaster_th8s_transparente.png",
    },
    {
        "id": 4,
        "nombre": "Next Level Racing F-GT",
        "categoria": "Cockpits",
        "descripcion": "Cockpit versátil",
        "precio": 200000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Nuevo",
        "destacado": True,
        "imagen": "images/products/next_level_racing_fgt_transparente.png",
    },
    {
        "id": 5,
        "nombre": "Volante Moza R5",
        "categoria": "Accesorios",
        "descripcion": "Volante de competición",
        "precio": 180000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Popular",
        "destacado": True,
        "imagen": "images/products/moza_r5_transparente.png",
    },
    {
        "id": 6,
        "nombre": "Pedales Heusinkveld Sprint",
        "categoria": "Pedales",
        "descripcion": "Pedales profesionales",
        "precio": 10000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Oferta",
        "destacado": False,
        "imagen": "images/products/heusinkveld_sprint.webp",
    },
    {
        "id": 7,
        "nombre": "Shifter Thrustmaster TH8A",
        "categoria": "Shifters",
        "descripcion": "Shifter magnético",
        "precio": 30000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/products/thrustmaster_th8a.webp",
    },
    {
        "id": 8,
        "nombre": "Cockpit Sim Lab GT1 Evo",
        "categoria": "Cockpits",
        "descripcion": "Cockpit profesional",
        "precio": 500000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Premium",
        "destacado": False,
        "imagen": "images/products/sim_lab_gt1_evo_transparente.png",
    },
    {
        "id": 9,
        "nombre": "Volante Logitech G Pro",
        "categoria": "Volantes",
        "descripcion": "Volante esports",
        "precio": 400000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/products/logitech_g_pro.webp",
    },
    {
        "id": 10,
        "nombre": "Monitor Samsung Odyssey",
        "categoria": "Accesorios",
        "descripcion": "Monitor curvo 27\"",
        "precio": 40000,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/products/samsung_odyssey_g5.webp",
    },
]

# Productos destacados (los primeros cinco del catálogo).
PRODUCTOS_DESTACADOS = [p for p in CATALOGO_PRODUCTOS if p["destacado"]]
