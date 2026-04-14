import pygame
import sys
from juego import Conecta4
from agente import AgenteP

pygame.init()

WIDTH = 700
HEIGHT = 700
SQUARE = 100

BLUE = (0,0,255)
RED = (255,0,0)
WHITE = (255,255,255)
BLACK = (0,0,0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Conecta 4 Q-Learning")

game = Conecta4()
agent = AgenteP(epsilon=0.2)
agent.cargar()

font = pygame.font.SysFont(None, 40)

turn = 1
game_over = False
winner_text = ""

last_state = None
last_action = None

def actualizar_tablero(tablero):
    screen.fill(BLACK)

    if game_over:
        text = winner_text
    else:
        text = "Turno: Jugador" if turn == 1 else "Turno: IA"

    label = font.render(text, True, WHITE)
    screen.blit(label, (20, 10))

    pygame.draw.rect(screen, (200,200,200), (500, 10, 150, 40))
    btn_text = font.render("Reiniciar", True, BLACK)
    screen.blit(btn_text, (510, 15))

    for c in range(7):
        for r in range(6):
            pygame.draw.rect(screen, WHITE, (c*SQUARE, (r+1)*SQUARE, SQUARE, SQUARE))
            
            color = BLACK
            if tablero[r][c] == 1:
                color = BLUE
            elif tablero[r][c] == 2:
                color = RED

            pygame.draw.circle(screen, color,
                (c*SQUARE + SQUARE//2, (r+1)*SQUARE + SQUARE//2),
                SQUARE//2 - 5)

    pygame.display.update()

def animar_caida(col, player):
    fila_final = None

    for r in reversed(range(6)):
        if game.tablero[r][col] == 0:
            fila_final = r
            break

    if fila_final is None:
        return

    for r in range(fila_final + 1):
        actualizar_tablero(game.tablero)

        color = BLUE if player == 1 else RED

        pygame.draw.circle(screen, color,
            (col*SQUARE + SQUARE//2, (r+1)*SQUARE + SQUARE//2),
            SQUARE//2 - 5)

        pygame.display.update()
        pygame.time.delay(50)

while True:
    actualizar_tablero(game.tablero)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            if 500 <= x <= 650 and 10 <= y <= 50:
                game.nuevo_juego()
                game_over = False
                winner_text = ""
                turn = 1
                last_state = None
                last_action = None
                continue

            if not game_over:
                col = x // SQUARE

                if turn == 1 and col in game.movimientos_validos():
                    animar_caida(col, 1)
                    game.poner_pieza(col, 1)

                    if game.validar_win(1):
                        winner_text = "Ganaste!"
                        game_over = True

                        if last_state is not None:
                            agent.actualizar(last_state, last_action, -1, agent.analizar_tablero(game.tablero), [])

                        agent.guardar()

                    elif game.empate():
                        winner_text = "Empate"
                        game_over = True
                        agent.guardar()
                    else:
                        turn = 2

    if turn == 2 and not game_over:
        state = agent.analizar_tablero(game.tablero)
        action = agent.accion_turno(state, game.movimientos_validos())
        
        animar_caida(action, 2)
        game.poner_pieza(action, 2)
        next_state = agent.analizar_tablero(game.tablero)

        recompensa = 0

        if game.validar_win(2):
            winner_text = "IA gana"
            game_over = True
            recompensa = 1

        elif game.empate():
            winner_text = "Empate"
            game_over = True
            recompensa = 0.5
        else:
            turn = 1

        if last_state is not None:
            agent.actualizar(last_state, last_action, recompensa, state, game.movimientos_validos())

        last_state = state
        last_action = action

        if game_over:
            agent.actualizar(state, action, recompensa, next_state, [])
            agent.guardar()