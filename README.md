# Ecosistema (Prototipo en consola)

Ejercicio rápido de programación en Python desarrollado en un día como simulación de ecosistema por turnos sobre una cuadrícula de `10x10`.

## Qué hace

- **Entidades y tablero:** clase `Bicho` (posición `x`, `y` y `energia`) y cuadrícula renderizada en consola (`.` vacío, `*` comida, `o` bicho vivo).
- **Movimiento y energía:** desplazamiento ortogonal aleatorio con control de límites del tablero y coste energético por turno.
- **Alimentación y regeneración:** detección de colisiones con comida (`set` de coordenadas) y aparición de nueva comida cada 4 turnos en casillas libres.
- **Simulación multi-bicho:** ejecución automática por turnos, registro de eventos y resumen final con supervivientes, energía y comidas consumidas.

## Ejecución

```bash
python3 ecosistema.py
