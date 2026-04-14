import numpy as np

rows = 6
cols = 7

class Conecta4:
    def __init__(self):
        self.tablero = np.zeros((rows, cols))
    
    def nuevo_juego(self):
        self.tablero = np.zeros((rows, cols))
        return self.tablero
    
    def movimientos_validos(self):
        return [c for c in range(cols) if self.tablero[0][c] == 0]
    
    def poner_pieza(self, col, player):
        for r in reversed(range(rows)):
            if self.tablero[r][col] == 0:
                self.tablero[r][col] = player
                return True
        return False
    
    def validar_win(self, player):
        for r in range(rows):
            for c in range(cols - 3):
                if all(self.tablero[r][c+i] == player for i in range(4)):
                    return True

        for c in range(cols):
            for r in range(rows - 3):
                if all(self.tablero[r+i][c] == player for i in range(4)):
                    return True

        for r in range(rows - 3):
            for c in range(cols - 3):
                if all(self.tablero[r+i][c+i] == player for i in range(4)):
                    return True

        for r in range(3, rows):
            for c in range(cols - 3):
                if all(self.tablero[r-i][c+i] == player for i in range(4)):
                    return True

        return False
    
    def empate(self):
        return all(self.tablero[0][c] != 0 for c in range(cols))