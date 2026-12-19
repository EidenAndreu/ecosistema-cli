alto = 10
ancho = 10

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

if __name__ == "__main__":
    tablero = crear_tablero(ancho, alto)
    print_tablero(tablero)
