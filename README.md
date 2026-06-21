# Sistema de Gestión de Restaurante

## Autor
Alejandro Baque

## Descripción
Este proyecto fue desarrollado utilizando Programación Orientada a Objetos en Python. El sistema permite gestionar de forma básica productos y clientes de un restaurante mediante una estructura modular organizada en carpetas y archivos independientes.

## Estructura del Proyecto

restaurante_app/
├── modelos/
│   ├── cliente.py
│   └── producto.py
├── servicios/
│   └── restaurante.py
└── main.py

## Explicación de los módulos

### producto.py
Contiene la clase Producto que representa los artículos disponibles en el restaurante.

### cliente.py
Contiene la clase Cliente que almacena información básica de los clientes.

### restaurante.py
Contiene la clase Restaurante encargada de administrar los productos y clientes registrados.

### main.py
Archivo principal donde se crean los objetos y se ejecuta el programa.

## Reflexión

La modularización permite dividir un proyecto en componentes independientes, facilitando la organización, el mantenimiento y la reutilización del código. Además, la separación de responsabilidades ayuda a que cada archivo tenga una función específica, mejorando la comprensión y escalabilidad del software.