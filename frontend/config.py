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
    "banner_car": "images/banners/banner_principal.webp",
    "banner_wheel": "images/banners/banner_wheel.webp",
    "banner_pedals": "images/banners/banner_pedals.webp",
    "cat_volantes": "images/categories/cat_volantes.webp",
    "cat_pedales": "images/categories/cat_pedales.webp",
    "cat_shifters": "images/categories/cat_shifters.webp",
    "cat_cockpits": "images/categories/cat_cockpits.webp",
    "cat_accesorios": "images/categories/cat_accesorios.webp",
    "cat_ofertas": "images/categories/cat_ofertas.webp",
    "prod_g923": "images/products/logitech_g923.webp",
    "prod_fanatec": "images/products/fanatec_csl_pedals.webp",
    "prod_th8s": "images/products/thrustmaster_th8s.webp",
    "prod_fgt": "images/products/next_level_racing_fgt.webp",
    "prod_moza": "images/products/moza_r5.webp",
    "side_headset": "images/banners/side_accesorios.webp",
    "side_support": "images/banners/side_accesorios.webp",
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

# Los datos de productos ahora se gestionan en frontend/catalogo.py
# (CATALOGO_PRODUCTOS). Esta sección se mantiene vacía intencionalmente.