import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Number Guessing Game")

# Colors
BG_COLOR = (30, 34, 45)
TEXT_COLOR = (240, 244, 248)
INPUT_BOX_COLOR = (50, 56, 72)
ACCENT_COLOR = (88, 166, 255)
SUCCESS_COLOR = (80, 200, 120)
ERROR_COLOR = (240, 90, 90)

# Fonts
title_font = pygame.font.SysFont("arial", 36, bold=True)
main_font = pygame.font.SysFont("arial", 26)
small_font = pygame.font.SysFont("arial", 20)


def reset_game():
    return {
        "secret": random.randint(1, 100),
        "user_input": "",
        "feedback": "Guess a number between 1 and 100",
        "feedback_color": TEXT_COLOR,
        "attempts": 0,
        "game_over": False,
    }


state = reset_game()
clock = pygame.time.Clock()

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if state["game_over"]:
                # Press R to restart after winning
                if event.key == pygame.K_r:
                    state = reset_game()
            else:
                # Handle number input
                if event.unicode.isdigit() and len(state["user_input"]) < 3:
                    state["user_input"] += event.unicode
                # Handle Backspace
                elif event.key == pygame.K_BACKSPACE:
                    state["user_input"] = state["user_input"][:-1]
                # Handle Enter / Return
                elif (
                    event.key in (pygame.K_RETURN, pygame.K_KP_ENTER)
                    and state["user_input"]
                ):
                    guess = int(state["user_input"])
                    state["attempts"] += 1
                    state["user_input"] = ""

                    if guess < 1 or guess > 100:
                        state["feedback"] = "Please stay between 1 and 100!"
                        state["feedback_color"] = ERROR_COLOR
                    elif guess < state["secret"]:
                        state["feedback"] = f"{guess} is too LOW! Try again."
                        state["feedback_color"] = ACCENT_COLOR
                    elif guess > state["secret"]:
                        state["feedback"] = f"{guess} is too HIGH! Try again."
                        state["feedback_color"] = ERROR_COLOR
                    else:
                        state["feedback"] = (
                            f"Correct! The number was {state['secret']}."
                        )
                        state["feedback_color"] = SUCCESS_COLOR
                        state["game_over"] = True

    # Draw background
    screen.fill(BG_COLOR)

    # Render Title
    title_surf = title_font.render("Number Guessing Game", True, ACCENT_COLOR)
    screen.blit(title_surf, title_surf.get_rect(center=(WIDTH // 2, 60)))

    # Render Feedback Message
    feedback_surf = main_font.render(
        state["feedback"], True, state["feedback_color"]
    )
    screen.blit(feedback_surf, feedback_surf.get_rect(center=(WIDTH // 2, 140)))

    # Draw Input Box
    input_rect = pygame.Rect(0, 0, 180, 60)
    input_rect.center = (WIDTH // 2, 230)
    pygame.draw.rect(screen, INPUT_BOX_COLOR, input_rect, border_radius=10)
    pygame.draw.rect(screen, ACCENT_COLOR, input_rect, width=2, border_radius=10)

    # Render Typed Number
    input_surf = title_font.render(state["user_input"], True, TEXT_COLOR)
    screen.blit(input_surf, input_surf.get_rect(center=input_rect.center))

    # Render Attempts Counter
    attempts_surf = small_font.render(
        f"Attempts: {state['attempts']}", True, TEXT_COLOR
    )
    screen.blit(attempts_surf, attempts_surf.get_rect(center=(WIDTH // 2, 310)))

    # Render Instructions
    if state["game_over"]:
        instr_text = "Press 'R' to play again"
        instr_color = SUCCESS_COLOR
    else:
        instr_text = "Type a number and press ENTER"
        instr_color = (160, 170, 185)

    instr_surf = small_font.render(instr_text, True, instr_color)
    screen.blit(instr_surf, instr_surf.get_rect(center=(WIDTH // 2, 380)))

    pygame.display.flip()
    clock.tick(60)