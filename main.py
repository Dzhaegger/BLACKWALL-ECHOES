import pygame
from synthex_logic import GameState
from visual_effects import GlitchEffect, draw_terminal_screen

# Inicialización de Pygame y la pantalla
pygame.init()
screen = pygame.display.set_mode((width, height), pygame.FULLSCREEN)
clock = pygame.time.Clock()

# Inicialización del estado del juego
game_state = GameState()
glitch_effect = GlitchEffect()

running = True
while running:
    # 1. Manejo de Eventos (input del usuario)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            game_state.handle_input(event)

    # 2. Actualización de la lógica del juego
    game_state.update()
    glitch_effect.update(game_state.threat_level)

    # 3. Renderizado (dibujo en pantalla)
    screen.fill(game_state.theme['background'])
    draw_terminal_screen(screen, game_state)
    glitch_effect.draw(screen)

    # Si la integridad del sistema llega a 0, activar la pantalla del Muro Negro
    if game_state.system_integrity <= 0:
        game_state.show_blackwall_sequence(screen)
        running = False # O reiniciar el juego

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
