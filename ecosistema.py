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
    for i in range (alto):
        fila = []
        for j in range(ancho):
            fila.append('.')  # Inicializa cada celda con '.'
        tablero.append(fila)
    return tablero

def print_tablero(tablero):
    for fila in tablero:
        print(" ".join(str(celda) for celda in fila))

def dibujar_tablero(ancho, alto, bichos, comidas):
    tablero = crear_tablero(ancho, alto)

    # Colocar comidas en el tablero
    for comida in comidas:
        x, y = comida
        if 0 <= x < ancho and 0 <= y < alto:
            tablero[y][x] = '*'  # Representa comida con '*'

    # Colocar bichos en el tablero
    for bicho in bichos:
        if 0 <= bicho.x < ancho and 0 <= bicho.y < alto:
            tablero[bicho.y][bicho.x] = 'o'  # Representa bicho con 'o'

    return tablero

def comer_si_hay_comida(bicho, comidas, ganancia=5):
    posicion = (bicho.x, bicho.y)
    if posicion in comidas:
        comidas.remove(posicion)  # Elimina la comida del conjunto
        bicho.energia += ganancia  # Aumenta la energía del bicho
        return True  # Indica que el bicho ha comido
    return False  # Indica que no había comida en la posición del bicho

def simulacion(bichos, comidas, ancho, alto):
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
            eventos.append(
                f"Bicho {i} ha comido en ({bicho.x}, {bicho.y}) [energía: {bicho.energia}]."
            )

    return eventos

if __name__ == "__main__":
    turnos = 10
    comidas = {(1, 1), (3, 4), (5, 5)}
    bichos = [Bicho(2, 3, 10)]

    print("Tablero inicial:\n")
    tablero = dibujar_tablero(ancho, alto, bichos, comidas)
    print_tablero(tablero)
    print("Energia inicial: ", bichos[0].energia)

    for turno in range(1, turnos + 1):
        eventos = simulacion(bichos, comidas, ancho, alto)
        print(f"\nTurno {turno}:\n")
        for evento in eventos:
            print(evento)
        tablero = dibujar_tablero(ancho, alto, bichos, comidas)
        print_tablero(tablero)
        print()

        if all(b.energia <= 0 for b in bichos):
            print("Todos los bichos han muerto. Fin de la simulación.")
            break

        if all(b.energia <= 0 for b in bichos):
             print("Todos los bichos han muerto. Fin de la simulación.")
             break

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