# Sistema de gestión de restaurante

**Estudiante:** Andrés Gilberto Coloma Freire

## Descripción

Este proyecto demuestra la organización modular de un programa Python con Programación Orientada a Objetos. El sistema registra productos (platos y bebidas) y clientes de un restaurante, y presenta la información en consola.

## Estructura

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

- `modelos/producto.py` define los productos y su representación en texto.
- `modelos/cliente.py` define los clientes y su representación en texto.
- `servicios/restaurante.py` administra las listas de productos y clientes.
- `main.py` crea objetos, los registra y muestra la información.

## Ejecución

Desde la carpeta `Semana04`, ejecuta:

```bash
python restaurante_app/main.py
```

En Windows también puedes usar `py` en lugar de `python`.

## Reflexión

La modularización permite separar cada responsabilidad y encontrar con facilidad dónde modificar una parte del programa. Los modelos representan los datos, mientras el servicio administra las operaciones del restaurante. Esta organización hace el código más claro y facilita ampliarlo sin concentrar todo en un solo archivo.
