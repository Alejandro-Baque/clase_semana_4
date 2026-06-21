# ==========================================================
# ARCHIVO PRINCIPAL (main.py)
# ----------------------------------------------------------
# Este archivo representa el punto de inicio del programa.
#
# Su función es:
# 1. Importar las clases necesarias.
# 2. Crear objetos Producto y Cliente.
# 3. Crear una instancia de Restaurante.
# 4. Registrar productos y clientes.
# 5. Mostrar la información almacenada.
# ==========================================================

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# ==========================================================
# CREACIÓN DE OBJETOS PRODUCTO
# ==========================================================

producto1 = Producto(
    "Hamburguesa Clásica",
    5.50,
    "Comida"
)

producto2 = Producto(
    "Jugo de Naranja",
    2.00,
    "Bebida"
)


# ==========================================================
# CREACIÓN DE OBJETOS CLIENTE
# ==========================================================

cliente1 = Cliente(
    "Carlos López",
    "0991234567"
)

cliente2 = Cliente(
    "María Gómez",
    "0987654321"
)


# ==========================================================
# CREACIÓN DEL RESTAURANTE
# ==========================================================

restaurante = Restaurante()


# ==========================================================
# REGISTRO DE PRODUCTOS
# ==========================================================

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)


# ==========================================================
# REGISTRO DE CLIENTES
# ==========================================================

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)


# ==========================================================
# VISUALIZACIÓN DE INFORMACIÓN
# ==========================================================

print("=== PRODUCTOS REGISTRADOS ===")
restaurante.mostrar_productos()

print("\n=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()