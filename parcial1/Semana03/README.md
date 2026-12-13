# Gestión de mascotas: Programación Tradicional y POO

**Estudiante:** Andrés Coloma

## Descripción

Este proyecto resuelve el registro y la presentación de los datos básicos de una mascota (nombre, especie y edad) con dos enfoques:

- **Programación Tradicional:** `programacion_tradicional/tradicional.py` solicita los datos por teclado y utiliza funciones para mostrarlos. No define clases.
- **Programación Orientada a Objetos:** `programacion_poo/mascota.py` define la clase `Mascota`, sus atributos y métodos. `programacion_poo/main.py` crea dos mascotas y ejecuta sus métodos.

## Ejecución

Desde esta carpeta, ejecuta:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

En Windows también puedes usar `py` en lugar de `python`.

## Reflexión

En la programación tradicional, los datos se solicitan y procesan mediante variables y funciones; es una solución directa para un caso pequeño. En la programación orientada a objetos, los datos y las acciones relacionadas se agrupan en la clase `Mascota`. Así, cada objeto conserva su propia información y puede ejecutar sus métodos, lo que facilita organizar y ampliar el programa cuando se manejan más mascotas.
