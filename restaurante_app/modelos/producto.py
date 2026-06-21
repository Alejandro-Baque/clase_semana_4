# ==========================================================
# CLASE: Producto
# ----------------------------------------------------------
# Esta clase representa un producto dentro de un sistema
# de gestión de restaurante.
#
# Cada objeto creado a partir de esta clase almacenará la
# información correspondiente a un producto específico.
#
# Atributos:
# - nombre    : Nombre del producto.
# - precio    : Precio del producto.
# - categoria : Tipo de producto (comida o bebida).
#
# Ejemplo de creación:
#
# producto1 = Producto(
#     "Hamburguesa",
#     5.50,
#     "Comida"
# )
# ==========================================================

class Producto:

    def __init__(self, nombre, precio, categoria):

        # Almacena el nombre del producto.
        self.nombre = nombre

        # Almacena el precio del producto.
        self.precio = precio

        # Almacena la categoría del producto.
        self.categoria = categoria

    def mostrar_informacion(self):

        return (
            f"Producto: {self.nombre} | "
            f"Precio: ${self.precio:.2f} | "
            f"Categoría: {self.categoria}"
        )

    def __str__(self):

        return f"{self.nombre} - ${self.precio:.2f}"