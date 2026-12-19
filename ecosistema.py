alto = 10
ancho = 10

class Bicho:
    def __init__(self, x, y, energia):
        self.x = x
        self.y = y
        self.energia = energia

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

if __name__ == "__main__":
    tablero = crear_tablero(ancho, alto)
    comidas = {(1, 1), (3, 4), (5, 5)}
    bichos = [Bicho(2, 3, 10)]
    tablero = dibujar_tablero(ancho, alto, bichos, comidas)
    print_tablero(tablero)