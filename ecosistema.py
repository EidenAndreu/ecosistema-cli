import random

alto = 10
ancho = 10

class Bicho:
    def __init__(self, x, y, energia):
        self.x = x
        self.y = y
        self.energia = energia

    def mover(self, dx, dy, ancho, alto):
        self.x += dx
        self.y += dy
        # Asegurarse de que el bicho no salga del tablero
        self.x = max(0, min(self.x, ancho - 1))
        self.y = max(0, min(self.y, alto - 1))
        self.energia = max(0, self.energia - 1)  # Reducir energía al moverse


def crear_tablero(ancho, alto):
    tablero = []
    for _ in range(alto):
        fila = ["." for _ in range(ancho)]  # Inicializa cada celda con '.'
        tablero.append(fila)
    return tablero


def print_tablero(tablero):
    for fila in tablero:
        print(" ".join(str(celda) for celda in fila))


def dibujar_tablero(ancho, alto, bichos, comidas):
    tablero = crear_tablero(ancho, alto)

    # Colocar comidas en el tablero
    for x, y in comidas:
        if 0 <= x < ancho and 0 <= y < alto:
            tablero[y][x] = "*"  # Representa comida con '*'

    # Colocar bichos en el tablero
    for bicho in bichos:
        if bicho.energia > 0 and 0 <= bicho.x < ancho and 0 <= bicho.y < alto:
            tablero[bicho.y][bicho.x] = "o"  # Representa bicho con 'o'

    return tablero


def comer_si_hay_comida(bicho, comidas, ganancia=5):
    posicion = (bicho.x, bicho.y)
    if posicion in comidas:
        comidas.remove(posicion)  # Elimina la comida del conjunto
        bicho.energia += ganancia  # Aumenta la energía del bicho
        return True  # Indica que el bicho ha comido
    return False  # Indica que no había comida en la posición del bicho


def generar_comida(comidas, ancho, alto, bichos, cantidad=1):
    ocupadas = set(comidas) | {(b.x, b.y) for b in bichos if b.energia > 0}
    libres = [
        (x, y)
        for x in range(ancho)
        for y in range(alto)
        if (x, y) not in ocupadas
    ]
    if not libres:
        return []

    nuevas = random.sample(libres, k=min(cantidad, len(libres)))
    comidas.update(nuevas)
    return nuevas


def simulacion(bichos, comidas, ancho, alto, comidas_por_bicho):
    direcciones = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Abajo, derecha, arriba, izquierda
    eventos = []

    for i, bicho in enumerate(bichos):
        if bicho.energia <= 0:
            eventos.append(f"Bicho {i} ha muerto por falta de energía.")
            continue  # Saltar a la siguiente iteración si el bicho está muerto

        dx, dy = random.choice(direcciones)
        bicho.mover(dx, dy, ancho, alto)
        eventos.append(
            f"Bicho {i} se movió a ({bicho.x}, {bicho.y}) [energía: {bicho.energia}]."
        )
        if comer_si_hay_comida(bicho, comidas):
            comidas_por_bicho[i] += 1
            eventos.append(
                f"Bicho {i} ha comido en ({bicho.x}, {bicho.y}) [energía: {bicho.energia}]."
            )

    return eventos


if __name__ == "__main__":
    turnos = 20
    comidas = {(1, 1), (3, 4), (5, 5)}
    bichos = [
        Bicho(2, 3, 10),
        Bicho(7, 8, 10),
        Bicho(4, 4, 10),
    ]

    print("Tablero inicial:\n")
    print_tablero(dibujar_tablero(ancho, alto, bichos, comidas))
    print("Energia inicial: ", [b.energia for b in bichos])

    comidas_por_bicho = [0] * len(bichos)
    total_generadas = 0
    turnos_ejecutados = 0

    for turno in range(1, turnos + 1):
        turnos_ejecutados = turno
        eventos = simulacion(bichos, comidas, ancho, alto, comidas_por_bicho)

        if turno % 4 == 0:
            nuevas = generar_comida(comidas, ancho, alto, bichos, cantidad=1)
            total_generadas += len(nuevas)
            for coord in nuevas:
                eventos.append(f"Nueva comida generada en {coord}.")

        print(f"\nTurno {turno}:\n")
        for evento in eventos:
            print(evento)
        print_tablero(dibujar_tablero(ancho, alto, bichos, comidas))
        print()

        if all(b.energia <= 0 for b in bichos):
            print("Todos los bichos han muerto. Fin de la simulación.")
            break

    vivos = sum(1 for b in bichos if b.energia > 0)
    print("=== Resumen final ===")
    print(f"Turnos ejecutados: {turnos_ejecutados}/{turnos}")
    print(f"Supervivientes: {vivos}/{len(bichos)}")
    print(f"Comidas restantes: {len(comidas)} (generadas extra: {total_generadas})")
    for i, b in enumerate(bichos):
        estado = "vivo" if b.energia > 0 else "muerto"
        print(
            f"  Bicho {i}: {estado} | pos=({b.x}, {b.y}) | "
            f"energía={b.energia} | comidas={comidas_por_bicho[i]}"
        )
    # Turno de prueba: mover el bicho a la derecha (dx=1, dy=0)
#     bichos[0].mover(1, 0, ancho, alto)
#     tablero = dibujar_tablero(ancho, alto, bichos, comidas)
#     print_tablero(tablero)
#     print("Energia después de mover: ", bichos[0].energia)
#     comer_si_hay_comida(bichos[0], comidas)
#     bichos[0].mover(0, 1, ancho, alto)  # Mover hacia abajo
#     comer_si_hay_comida(bichos[0], comidas)
#     tablero = dibujar_tablero(ancho, alto, bichos, comidas)
#     print_tablero(tablero)
#     print("Energia después de mover: ", bichos[0].energia)