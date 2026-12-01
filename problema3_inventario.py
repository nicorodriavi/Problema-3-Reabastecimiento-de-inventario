"""Solución del Problema 3: reabastecimiento de inventario"""


inventario = [
    ["A001", "Teclado", 8, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 6],
    ["A004", "Cable HDMI", 20, 12],
    ["A005", "Audífonos", 4, 8],
    ["A006", "Webcam", 5, 5],
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Retorna las unidades faltantes para llegar al stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte(articulos):
    """Recorre el inventario y muestra la cantidad que debe pedirse."""
    encabezado = f"{'Código':<8} {'Artículo':<16} {'Actual':>8} {'Mínimo':>8} {'Pedir':>8}  Estado"
    print("=" * len(encabezado))
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * len(encabezado))
    print(encabezado)
    print("-" * len(encabezado))

    total_reabastecer = 0
    for articulo in articulos:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        if cantidad > 0:
            estado = "Reabastecer"
            total_reabastecer += 1
        else:
            estado = "Stock suficiente"
        print(f"{codigo:<8} {nombre:<16} {stock_actual:>8} {stock_minimo:>8} {cantidad:>8}  {estado}")

    print("-" * len(encabezado))
    print(f"Total de artículos que requieren reabastecimiento: {total_reabastecer}")


if __name__ == "__main__":
    mostrar_reporte(inventario)
