# ==========================================================
# CLASE: Restaurante
# ----------------------------------------------------------
# Esta clase representa un restaurante encargado de
# administrar productos y clientes.
#
# Su función principal es almacenar, organizar y mostrar
# la información registrada dentro del sistema.
#
# Atributos:
# - productos : Lista que almacena los productos.
# - clientes  : Lista que almacena los clientes.
#
# Ejemplo de creación:
#
# restaurante = Restaurante()
# ==========================================================

class Restaurante:

    def __init__(self):

        # Lista donde se almacenarán los productos.
        self.productos = []

        # Lista donde se almacenarán los clientes.
        self.clientes = []

    def agregar_producto(self, producto):

        self.productos.append(producto)

    def agregar_cliente(self, cliente):

        self.clientes.append(cliente)

    def mostrar_productos(self):

        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):

        for cliente in self.clientes:
            print(cliente)