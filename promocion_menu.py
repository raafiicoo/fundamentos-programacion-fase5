"""Problema 2: promoción en el menú de un restaurante."""

CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL = 20_000
DESCUENTO = 15

MENU = [
    ["Hamburguesa", "Plato fuerte", 28_000],
    ["Pasta", "Plato fuerte", 24_000],
    ["Arroz con pollo", "Plato fuerte", 20_000],
    ["Ensalada", "Plato fuerte", 18_000],
    ["Limonada", "Bebida", 7_000],
    ["Torta familiar", "Postre", 25_000],
]


def calcular_precio_final(categoria, precio_base):
    """Devuelve el precio final en pesos, redondeado al peso más cercano."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return (precio_base * (100 - DESCUENTO) + 50) // 100
    return precio_base


def mostrar_informe(menu):
    print(f"{'Producto':<20} {'Precio base (COP)':>18} {'Precio final (COP)':>19}")
    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre:<20} {precio_base:>18,} {precio_final:>19,}")


if __name__ == "__main__":
    mostrar_informe(MENU)
