# 🍽️ Sistema de Gestión de Restaurante

## Autor

**Alejandro Baque**

## Descripción

Este proyecto fue desarrollado en Python utilizando los principios de la Programación Orientada a Objetos (POO). El sistema permite gestionar de forma básica la información de productos y clientes dentro de un restaurante mediante una estructura modular organizada en diferentes carpetas y archivos.

El objetivo principal es demostrar el uso de clases, objetos, atributos, métodos, constructores, método especial `__str__()`, importaciones entre módulos y separación de responsabilidades dentro de un proyecto Python.

---

## Estructura del Proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

---

## Descripción de los Módulos

### modelos/producto.py

Contiene la clase `Producto`, encargada de representar los productos disponibles en el restaurante. Cada producto almacena información como nombre, precio y categoría.

### modelos/cliente.py

Contiene la clase `Cliente`, que representa a los clientes registrados en el sistema. Cada cliente almacena información básica como nombre y número telefónico.

### servicios/restaurante.py

Contiene la clase `Restaurante`, encargada de administrar los productos y clientes mediante listas internas y métodos de gestión.

### main.py

Es el archivo principal del programa. Aquí se crean los objetos, se registran dentro del restaurante y se muestra la información almacenada en consola.

---

## Funcionalidades

* Registro de productos del restaurante.
* Registro de clientes.
* Gestión de información mediante clases y objetos.
* Uso de constructores (`__init__()`).
* Uso del método especial (`__str__()`).
* Organización modular del proyecto.
* Comunicación entre archivos mediante importaciones.

---

## Reflexión

La modularización es una práctica fundamental en el desarrollo de software porque permite dividir un sistema en componentes independientes con responsabilidades específicas. Esta organización facilita el mantenimiento, la reutilización y la comprensión del código. Además, la Programación Orientada a Objetos permite representar elementos del mundo real mediante clases y objetos, logrando aplicaciones más estructuradas, escalables y fáciles de administrar.
