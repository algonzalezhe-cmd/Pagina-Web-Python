import flet as ft

from .catalogo import CATALOGO_PRODUCTOS

# ---------------------------------------------------------------------------
# Personalización rápida de colores y tipografía de TechStore.
# ---------------------------------------------------------------------------
COLOR_BG = "#F8F6F6"
COLOR_TEXT = "#080D2B"
COLOR_TEXT_SECONDARY = "#555E78"
COLOR_BLUE = "#073BE8"
COLOR_BLUE_TEXT = "#FFFFFF"
COLOR_LAVENDER = "#E8E8FC"
COLOR_BORDER = "#DADCE7"
COLOR_CARD = "#FCFBFC"
FONT = "Segoe UI"

def build_header():
    return ft.Container(
        height=76,
        padding=ft.padding.Padding.symmetric(horizontal=28),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        # Logotipo del encabezado: sustituye este icono por una imagen local.
                        ft.Icon(ft.Icons.MEMORY, color=COLOR_BLUE, size=32),
                        ft.Text("TechStore", size=36, weight=ft.FontWeight.BOLD, color=COLOR_TEXT, font_family=FONT),
                    ],
                ),
                ft.Container(
                    width=535,
                    height=48,
                    border=ft.border.Border.all(1, COLOR_BORDER),
                    border_radius=8,
                    padding=ft.padding.Padding.symmetric(horizontal=12),
                    content=ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                        controls=[
                            ft.Icon(ft.Icons.SEARCH, color=COLOR_TEXT_SECONDARY, size=20),
                            ft.TextField(
                                hint_text="Buscar productos",
                                border=ft.InputBorder.NONE,
                                expand=True,
                                text_size=14,
                                color=COLOR_TEXT,
                            ),
                        ],
                    ),
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=16,
                    controls=[
                        ft.Text("Catálogo", size=15, weight=ft.FontWeight.W_500, color=COLOR_TEXT, font_family=FONT),
                        ft.Text("Ofertas", size=15, weight=ft.FontWeight.W_500, color=COLOR_TEXT, font_family=FONT),
                        ft.Container(
                            border=ft.border.Border.all(1, COLOR_BORDER),
                            border_radius=8,
                            padding=ft.padding.Padding.symmetric(horizontal=14, vertical=8),
                            content=ft.Row(
                                spacing=6,
                                controls=[
                                    ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, size=18, color=COLOR_TEXT),
                                    ft.Text("Carrito", size=15, weight=ft.FontWeight.W_500, color=COLOR_TEXT, font_family=FONT),
                                ],
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )


def build_banner():
    # La interfaz actual solo tiene este banner. Los banners secundarios aún no existen.
    return ft.Container(
        height=330,
        border_radius=18,
        margin=ft.margin.Margin.symmetric(horizontal=28, vertical=12),
        gradient=ft.LinearGradient(
            begin=ft.alignment.Alignment(-1, 0),
            end=ft.alignment.Alignment(1, 0),
            colors=[COLOR_LAVENDER, "#DCE3F8"],
        ),
        content=ft.Row(
            controls=[
                ft.Container(
                    expand=1,
                    padding=48,
                    content=ft.Column(
                        spacing=16,
                        controls=[
                            ft.Text("Tecnología para", size=58, weight=ft.FontWeight.BOLD, color=COLOR_TEXT, font_family=FONT),
                            ft.Text("tu día a día", size=58, weight=ft.FontWeight.BOLD, color=COLOR_TEXT, font_family=FONT),
                            ft.Container(
                                bgcolor=COLOR_BLUE,
                                border_radius=8,
                                padding=ft.padding.Padding.symmetric(horizontal=24, vertical=12),
                                content=ft.Text("Ver catálogo", size=16, weight=ft.FontWeight.W_500, color=COLOR_BLUE_TEXT, font_family=FONT),
                            ),
                        ],
                    ),
                ),
                ft.Container(
                    expand=1,
                    alignment=ft.alignment.Alignment(1, 0),
                    padding=20,
                    content=ft.Image(
                        src="images/banner-techstore.png",  # Imagen del banner principal, relativa a assets/.
                        fit=ft.BoxFit.CONTAIN,
                        width=520,
                        height=290,
                    ),
                ),
            ],
        ),
    )


def build_categories():
    items = [
        ("Todos", True),
        ("Computadoras", False),
        ("Audio", False),
        ("Accesorios", False),
    ]
    icons = [ft.Icons.GRID_VIEW, ft.Icons.LAPTOP, ft.Icons.HEADPHONES, ft.Icons.MOUSE]
    controls = []
    for (label, selected), icon in zip(items, icons):
        controls.append(
            ft.Container(
                height=56,
                border_radius=28,
                bgcolor=COLOR_BLUE if selected else COLOR_LAVENDER,
                padding=ft.padding.Padding.symmetric(horizontal=20),
                content=ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(icon, size=20, color=COLOR_BLUE_TEXT if selected else COLOR_TEXT),
                        ft.Text(label, size=15, weight=ft.FontWeight.W_500, color=COLOR_BLUE_TEXT if selected else COLOR_TEXT, font_family=FONT),
                    ],
                ),
            )
        )
    return ft.Container(
        margin=ft.margin.Margin.only(left=28, right=28, top=26, bottom=12),
        content=ft.Row(spacing=12, controls=controls),
    )


def build_catalog_header():
    def selector(label, value):
        return ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(label, size=15, weight=ft.FontWeight.W_500, color=COLOR_TEXT, font_family=FONT),
                ft.Container(
                    border=ft.border.Border.all(1, COLOR_BORDER),
                    border_radius=8,
                    padding=ft.padding.Padding.symmetric(horizontal=12, vertical=8),
                    content=ft.Row(
                        spacing=6,
                        controls=[
                            ft.Text(value, size=14, color=COLOR_TEXT, font_family=FONT),
                            ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, size=18, color=COLOR_TEXT_SECONDARY),
                        ],
                    ),
                ),
            ],
        )

    return ft.Container(
        margin=ft.margin.Margin.symmetric(horizontal=28, vertical=12),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("Catálogo", size=44, weight=ft.FontWeight.BOLD, color=COLOR_TEXT, font_family=FONT),
                ft.Row(spacing=24, controls=[selector("Precio", "Todos los precios"), selector("Ordenar", "Más relevantes")]),
            ],
        ),
    )


def build_product_card(name, price, image_src):
    return ft.Container(
        col={"xs": 12, "sm": 6, "lg": 3},
        border=ft.border.Border.all(1, COLOR_BORDER),
        border_radius=12,
        bgcolor=COLOR_CARD,
        padding=12,
        content=ft.Column(
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Image(
                    src=image_src,
                    height=190,
                    fit=ft.BoxFit.COVER,
                    border_radius=8,
                    error_content=ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED, color=COLOR_TEXT_SECONDARY),
                ),
                ft.Text(name, size=23, weight=ft.FontWeight.BOLD, color=COLOR_TEXT, font_family=FONT),
                ft.Text(price, size=27, weight=ft.FontWeight.BOLD, color=COLOR_TEXT, font_family=FONT),
                ft.Container(
                    bgcolor=COLOR_BLUE,
                    border_radius=8,
                    padding=ft.padding.Padding.symmetric(vertical=10),
                    alignment=ft.alignment.Alignment(0, 0),
                    content=ft.Text("Agregar", size=15, weight=ft.FontWeight.W_500, color=COLOR_BLUE_TEXT, font_family=FONT),
                ),
            ],
        ),
    )


def build_products():
    cards = []
    for product in CATALOGO_PRODUCTOS:
        price = f"₡{product['precio']:,}".replace(",", " ")
        cards.append(build_product_card(product["nombre"], price, product["imagen"]))
    return ft.Container(
        margin=ft.margin.Margin.symmetric(horizontal=28, vertical=12),
        content=ft.ResponsiveRow(spacing=14, run_spacing=14, controls=cards),
    )


def build_footer():
    return ft.Container(
        margin=ft.margin.Margin.only(left=28, right=28, top=24, bottom=24),
        border=ft.border.Border.only(top=ft.BorderSide(1, COLOR_BORDER)),
        padding=ft.padding.Padding.only(top=16),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    spacing=8,
                    controls=[
                        # Logotipo del pie: usa aquí la misma imagen que en el encabezado.
                        ft.Icon(ft.Icons.MEMORY, color=COLOR_BLUE, size=24),
                        ft.Text("TechStore", size=20, weight=ft.FontWeight.BOLD, color=COLOR_TEXT, font_family=FONT),
                    ],
                ),
                ft.Row(
                    spacing=24,
                    controls=[
                        ft.Text("Contacto", size=14, color=COLOR_TEXT_SECONDARY, font_family=FONT),
                        ft.Text("Envíos y devoluciones", size=14, color=COLOR_TEXT_SECONDARY, font_family=FONT),
                    ],
                ),
            ],
        ),
    )


def build_page(page: ft.Page):
    page.title = "TechStore"
    page.bgcolor = COLOR_BG
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 0
    page.add(
        build_header(),
        build_banner(),
        build_categories(),
        build_catalog_header(),
        build_products(),
        build_footer(),
    )
    return page
