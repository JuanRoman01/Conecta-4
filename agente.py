import numpy as np
import pickle
import random

class AgenteP:
    def __init__(self, alpha=0.1, gamma=0.9, epsilon=0.2):
        self.q = {}
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def analizar_tablero(self, tablero):
        return tuple(tablero.flatten())

    def accion_turno(self, state, movimientos_validos):
        if random.random() < self.epsilon:
            return random.choice(movimientos_validos)
        
        qs = [self.q.get((state, a), 0) for a in movimientos_validos]
        return movimientos_validos[np.argmax(qs)]

    def actualizar(self, state, accion, recompensa, next_state, movimientos_validos):
        max_q = max([self.q.get((next_state, a), 0) for a in movimientos_validos], default=0)
        old_q = self.q.get((state, accion), 0)
        
        self.q[(state, accion)] = old_q + self.alpha * (recompensa + self.gamma * max_q - old_q)

    def guardar(self):
        with open("qtable.pkl", "wb") as f:
            pickle.dump(self.q, f)

    def cargar(self):
        try:
            with open("qtable.pkl", "rb") as f:
                self.q = pickle.load(f)
        except:
            pass