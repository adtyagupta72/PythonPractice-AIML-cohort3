import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animal Emoji Memory Game")

# Grid settings (4x4 = 16 cards)
ROWS, COLS = 4, 4
CARD_SIZE = 110
GAP = 15
GRID_WIDTH = COLS * CARD_SIZE + (COLS - 1) * GAP
GRID_HEIGHT = ROWS * CARD_SIZE + (ROWS - 1) * GAP
START_X = (WIDTH - GRID_WIDTH) // 2
START_Y = 110

# Colors
BG_COLOR = (30, 34, 45)
CARD_BACK_COLOR = (65, 105, 225)
CARD_HOVER_COLOR = (85, 125, 245)
CARD_FRONT_COLOR = (240, 244, 248)
CARD_MATCHED_COLOR = (190, 240, 200)
TEXT_COLOR = (240, 244, 248)
ACCENT_COLOR = (88, 166, 255)
SUCCESS_COLOR = (80, 200, 120)

# Fonts
title_font = pygame.font.SysFont("arial", 32, bold=True)
info_font = pygame.font.SysFont("arial", 22)

# Load system emoji font for rendering animal emojis cleanly across OSes
emoji_font_names = ["segoe ui emoji", "apple color emoji", "noto color emoji", "arial"]
emoji_font = pygame.font.SysFont(emoji_font_names, 54)

# 8 pairs of animal emojis (16 total)
ANIMALS = ["🐶", "🐱", "🦊", "🐻", "🐼", "🦁", "🐸", "🐧"]


def reset_game():
    deck = ANIMALS * 2
    random.shuffle(deck)

    cards = []
    for row in range(ROWS):
        for col in range(COLS):
            x = START_X + col * (CARD_SIZE + GAP)
            y = START_Y + row * (CARD_SIZE + GAP)
            rect = pygame.Rect(x, y, CARD_SIZE, CARD_SIZE)
            cards.append({
                "emoji": deck.pop(),
                "rect": rect,
                "revealed": False,
                "matched": False,
            })

    return {
        "cards": cards,
        "selected": [],
        "moves": 0,
        "matches": 0,
        "hide_timer": 0,
        "game_over": False,
    }


state = reset_game()
clock = pygame.time.Clock()

# Main game loop
while True:
    current_time = pygame.time.get_ticks()
    mouse_pos = pygame.mouse.get_pos()

    # Flip unmatched pairs back over after a short delay (800ms)
    if len(state["selected"]) == 2 and current_time >= state["hide_timer"]:
        idx1, idx2 = state["selected"]
        state["cards"][idx1]["revealed"] = False
        state["cards"][idx2]["revealed"] = False
        state["selected"] = []

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                state = reset_game()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            # Allow clicking only when fewer than 2 cards are currently flipped
            if not state["game_over"] and len(state["selected"]) < 2:
                for i, card in enumerate(state["cards"]):
                    if (
                        card["rect"].collidepoint(event.pos)
                        and not card["revealed"]
                        and not card["matched"]
                    ):
                        card["revealed"] = True
                        state["selected"].append(i)

                        if len(state["selected"]) == 2:
                            state["moves"] += 1
                            idx1, idx2 = state["selected"]
                            card1 = state["cards"][idx1]
                            card2 = state["cards"][idx2]

                            if card1["emoji"] == card2["emoji"]:
                                card1["matched"] = True
                                card2["matched"] = True
                                state["matches"] += 1
                                state["selected"] = []

                                if state["matches"] == len(ANIMALS):
                                    state["game_over"] = True
                            else:
                                # Keep cards visible for 800 milliseconds before hiding
                                state["hide_timer"] = current_time + 800
                        break

    # Draw background
    screen.fill(BG_COLOR)

    # Render Header & Stats
    title_surf = title_font.render("Animal Memory Match", True, ACCENT_COLOR)
    screen.blit(title_surf, title_surf.get_rect(center=(WIDTH // 2, 40)))

    stats_text = f"Moves: {state['moves']}   |   Pairs: {state['matches']}/{len(ANIMALS)}"
    stats_surf = info_font.render(stats_text, True, TEXT_COLOR)
    screen.blit(stats_surf, stats_surf.get_rect(center=(WIDTH // 2, 80)))

    # Draw 4x4 Card Grid
    for card in state["cards"]:
        rect = card["rect"]

        if card["matched"]:
            pygame.draw.rect(screen, CARD_MATCHED_COLOR, rect, border_radius=12)
            pygame.draw.rect(screen, SUCCESS_COLOR, rect, width=3, border_radius=12)
            emoji_surf = emoji_font.render(card["emoji"], True, (0, 0, 0))
            screen.blit(emoji_surf, emoji_surf.get_rect(center=rect.center))

        elif card["revealed"]:
            pygame.draw.rect(screen, CARD_FRONT_COLOR, rect, border_radius=12)
            pygame.draw.rect(screen, ACCENT_COLOR, rect, width=3, border_radius=12)
            emoji_surf = emoji_font.render(card["emoji"], True, (0, 0, 0))
            screen.blit(emoji_surf, emoji_surf.get_rect(center=rect.center))

        else:
            color = (
                CARD_HOVER_COLOR
                if rect.collidepoint(mouse_pos) and len(state["selected"]) < 2
                else CARD_BACK_COLOR
            )
            pygame.draw.rect(screen, color, rect, border_radius=12)
            pygame.draw.rect(screen, (255, 255, 255), rect, width=2, border_radius=12)

            q_surf = title_font.render("?", True, (220, 230, 255))
            screen.blit(q_surf, q_surf.get_rect(center=rect.center))

    # Render Footer Instructions / Win Message
    if state["game_over"]:
        footer_text = f"You won in {state['moves']} moves! Press 'R' to play again."
        footer_color = SUCCESS_COLOR
    else:
        footer_text = "Click two tiles to match animals  •  Press 'R' to reset"
        footer_color = (160, 170, 185)

    footer_surf = info_font.render(footer_text, True, footer_color)
    screen.blit(footer_surf, footer_surf.get_rect(center=(WIDTH // 2, HEIGHT - 35)))

    pygame.display.flip()
    clock.tick(60)