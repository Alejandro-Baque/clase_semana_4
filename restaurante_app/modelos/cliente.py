# ==========================================================
# CLASE: Cliente
# ----------------------------------------------------------
# Esta clase representa a un cliente dentro del sistema
# del restaurante.
#
# Cada objeto creado a partir de esta clase almacenará
# información básica de una persona que consume productos
# o realiza pedidos.
#
# Atributos:
# - nombre   : Nombre completo del cliente.
# - telefono : Número telefónico del cliente.
#
# Ejemplo de creación:
#
# cliente1 = Cliente(
#     "Carlos López",
#     "0991234567"
# )
# ==========================================================

class Cliente:

    def __init__(self, nombre, telefono):

        # Almacena el nombre del cliente.
        self.nombre = nombre

        # Almacena el teléfono del cliente.
        self.telefono = telefono

    def mostrar_informacion(self):

        return f"{self.nombre} ({self.telefono})"

    def __str__(self):

        return self.nombre