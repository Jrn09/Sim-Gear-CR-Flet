"""Configuración visual y datos estáticos de SIMGEAR CR.

Todo lo que se puede personalizar manualmente (colores, fuentes, tamaños,
imágenes y textos de ejemplo) está centralizado en este archivo.
Cambia aquí los valores y el aspecto de la tienda se actualizará sin tocar
la lógica de los componentes.
"""

# ---------------------------------------------------------------------------
# PALETA DE COLORES (hex). Formato "#RRGGBB" o "#AARRGGBB" (con transparencia).
# ---------------------------------------------------------------------------
BG_PRIMARY = "#090E15"      # Fondo principal
BG_SECONDARY = "#111923"    # Fondo secundario (barra de navegación, footer)
CARD_BG = "#151F2B"         # Tarjetas de productos
PANEL_BG = "#121B26"        # Paneles y contenedores (filtros, banners)
BORDER = "#29394B"          # Bordes
BLUE = "#008FFF"            # Azul eléctrico principal
BLUE_LIGHT = "#00B8FF"      # Azul de resaltado
TEXT = "#FFFFFF"            # Texto principal
TEXT_SEC = "#B8C3D0"        # Texto secundario
TEXT_DIS = "#778494"        # Texto desactivado
GREEN = "#16C746"           # Etiquetas verdes
RED = "#F52235"             # Etiquetas rojas
YELLOW = "#FFC400"          # Estrella de destacados
SEARCH_BG = "#E8ECF1"       # Fondo del campo de búsqueda
OVERLAY = "#CC090E15"       # Capa oscura translúcida para el banner

# ---------------------------------------------------------------------------
# TIPOGRAFÍA. Las fuentes se registran en main.py (page.fonts).
# ---------------------------------------------------------------------------
FONT_BODY = "Montserrat"          # Texto general
FONT_TITLE = "RajdhaniBold"       # Títulos grandes deportivos
FONT_TITLE_MED = "RajdhaniSemiBold"
FONT_TITLE_REG = "Rajdhani"

# ---------------------------------------------------------------------------
# TAMAÑOS PRINCIPALES (píxeles)
# ---------------------------------------------------------------------------
HEADER_H = 80
NAV_H = 45
BANNER_H = 280
RADIUS = 14           # Radio de esquinas por defecto
RADIUS_SM = 10
CARD_PAD = 14         # Padding interior de tarjetas

# ---------------------------------------------------------------------------
# RUTAS DE IMÁGENES (relativas a la carpeta assets/)
# ---------------------------------------------------------------------------
IMG = {
    "banner_car": "images/banner_car.jpg",
    "banner_wheel": "images/banner_wheel.jpg",
    "banner_pedals": "images/banner_pedals.jpg",
    "cat_volantes": "images/cat_volantes.jpg",
    "cat_pedales": "images/cat_pedales.jpg",
    "cat_shifters": "images/cat_shifters.jpg",
    "cat_cockpits": "images/cat_cockpits.jpg",
    "cat_accesorios": "images/cat_accesorios.jpg",
    "cat_ofertas": "images/cat_ofertas.jpg",
    "prod_g923": "images/prod_g923.jpg",
    "prod_fanatec": "images/prod_fanatec.jpg",
    "prod_th8s": "images/prod_th8s_alt.jpg",
    "prod_fgt": "images/cat_cockpits.jpg",
    "side_headset": "images/side_headset.jpg",
    "side_support": "images/side_support.jpg",
}

# ---------------------------------------------------------------------------
# DATOS ESTÁTICOS DE EJEMPLO (solo para mostrar; sin lógica de negocio)
# ---------------------------------------------------------------------------
NAV_ITEMS = [
    ("Inicio", "home"),
    ("Categorías", "grid"),
    ("Novedades", "new"),
    ("Sobre Nosotros", "info"),
    ("Contacto", "mail"),
]

CATEGORIES = [
    ("Volantes", IMG["cat_volantes"]),
    ("Pedales", IMG["cat_pedales"]),
    ("Shifters", IMG["cat_shifters"]),
    ("Cockpits", IMG["cat_cockpits"]),
    ("Accesorios", IMG["cat_accesorios"]),
    ("Ofertas", IMG["cat_ofertas"]),
]

FILTER_CATEGORIES = ["Volantes", "Pedales", "Shifters", "Cockpits", "Accesorios"]
FILTER_BRANDS = ["Logitech", "Fanatec", "Thrustmaster", "Moza", "Otros"]

PRODUCTS = [
    {
        "name": "Logitech G923",
        "desc": "Volante para Sim Racing",
        "price": "$349.00",
        "old": None,
        "badge": "¡Nuevo!",
        "badge_color": GREEN,
        "img": IMG["prod_g923"],
    },
    {
        "name": "Fanatec CSL Pedals",
        "desc": "Pedales de alto rendimiento",
        "price": "$249.00",
        "old": "$299.00",
        "badge": "Oferta",
        "badge_color": RED,
        "img": IMG["prod_fanatec"],
    },
    {
        "name": "Thrustmaster TH8S",
        "desc": "Shifter 8 velocidades",
        "price": "$129.00",
        "old": None,
        "badge": "Más vendido",
        "badge_color": BLUE,
        "img": IMG["prod_th8s"],
    },
    {
        "name": "Next Level Racing F-GT",
        "desc": "Cockpit versátil",
        "price": "$599.00",
        "old": None,
        "badge": "Nuevo",
        "badge_color": GREEN,
        "img": IMG["prod_fgt"],
    },
]