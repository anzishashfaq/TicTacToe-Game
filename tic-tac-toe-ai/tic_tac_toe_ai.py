"""
TIC-TAC-TOE with AI (Minimax - Unbeatable) - Pygame Edition
Run: python 4_tic_tac_toe_ai.py
Controls: Click a cell to play as X. AI (O) responds automatically.
Press R to restart, ESC to quit.
"""

import pygame
import sys
import math

pygame.init()

WIDTH, HEIGHT = 600, 720
BOARD_SIZE = 600
CELL = BOARD_SIZE // 3

# ---------- Colors (Sunset gradient theme) ----------
BG_TOP = (25, 20, 45)
BG_BOTTOM = (60, 25, 60)
GRID_COLOR = (255, 180, 120)
X_COLOR = (255, 100, 130)
O_COLOR = (100, 220, 255)
WIN_LINE = (255, 220, 90)
TEXT_COLOR = (250, 245, 240)
HUD_BG = (20, 16, 35)
ACCENT = (255, 180, 120)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe with AI")
clock = pygame.time.Clock()

font_big = pygame.font.SysFont("georgia", 46, bold=True)
font_med = pygame.font.SysFont("georgia", 26, bold=True)
font_small = pygame.font.SysFont("georgia", 18)

HUMAN, AI, EMPTY = 'X', 'O', None


def draw_gradient(surface, top_color, bottom_color, y_offset, height):
    for i in range(height):
        ratio = i / height
        r = top_color[0] + (bottom_color[0] - top_color[0]) * ratio
        g = top_color[1] + (bottom_color[1] - top_color[1]) * ratio
        b = top_color[2] + (bottom_color[2] - top_color[2]) * ratio
        pygame.draw.line(surface, (int(r), int(g), int(b)), (0, y_offset + i), (WIDTH, y_offset + i))


WIN_COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def check_winner(board):
    for combo in WIN_COMBOS:
        a, b, c = combo
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], combo
    if all(cell is not None for cell in board):
        return "draw", None
    return None, None


def minimax(board, depth, is_maximizing, alpha, beta):
    winner, _ = check_winner(board)
    if winner == AI:
        return 10 - depth
    elif winner == HUMAN:
        return depth - 10
    elif winner == "draw":
        return 0

    if is_maximizing:
        best = -math.inf
        for i in range(9):
            if board[i] is None:
                board[i] = AI
                score = minimax(board, depth + 1, False, alpha, beta)
                board[i] = None
                best = max(best, score)
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] is None:
                board[i] = HUMAN
                score = minimax(board, depth + 1, True, alpha, beta)
                board[i] = None
                best = min(best, score)
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best


def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] is None:
            board[i] = AI
            score = minimax(board, 0, False, -math.inf, math.inf)
            board[i] = None
            if score > best_score:
                best_score = score
                move = i
    return move


def draw_board(board, hover_cell, win_combo):
    draw_gradient(screen, BG_TOP, BG_BOTTOM, 120, BOARD_SIZE)

    for i in range(1, 3):
        pygame.draw.line(screen, GRID_COLOR, (i * CELL, 120), (i * CELL, 120 + BOARD_SIZE), 4)
        pygame.draw.line(screen, GRID_COLOR, (0, 120 + i * CELL), (WIDTH, 120 + i * CELL), 4)

    if hover_cell is not None and board[hover_cell] is None:
        row, col = hover_cell // 3, hover_cell % 3
        overlay = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
        overlay.fill((255, 255, 255, 20))
        screen.blit(overlay, (col * CELL, 120 + row * CELL))

    for i, val in enumerate(board):
        row, col = i // 3, i % 3
        cx, cy = col * CELL + CELL // 2, 120 + row * CELL + CELL // 2
        if val == HUMAN:
            draw_x(cx, cy)
        elif val == AI:
            draw_o(cx, cy)

    if win_combo:
        a, c = win_combo[0], win_combo[2]
        ar, ac = a // 3, a % 3
        cr, cc = c // 3, c % 3
        x1, y1 = ac * CELL + CELL // 2, 120 + ar * CELL + CELL // 2
        x2, y2 = cc * CELL + CELL // 2, 120 + cr * CELL + CELL // 2
        pygame.draw.line(screen, WIN_LINE, (x1, y1), (x2, y2), 10)


def draw_x(cx, cy):
    s = CELL * 0.28
    pygame.draw.line(screen, X_COLOR, (cx - s, cy - s), (cx + s, cy + s), 14)
    pygame.draw.line(screen, X_COLOR, (cx + s, cy - s), (cx - s, cy + s), 14)


def draw_o(cx, cy):
    s = CELL * 0.3
    pygame.draw.circle(screen, O_COLOR, (cx, cy), int(s), 12)


def draw_hud(status, score):
    pygame.draw.rect(screen, HUD_BG, (0, 0, WIDTH, 120))
    pygame.draw.line(screen, ACCENT, (0, 120), (WIDTH, 120), 3)
    title = font_med.render("TIC-TAC-TOE", True, ACCENT)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 14))
    status_text = font_small.render(status, True, TEXT_COLOR)
    screen.blit(status_text, (WIDTH // 2 - status_text.get_width() // 2, 54))
    score_text = font_small.render(
        f"You: {score['X']}   AI: {score['O']}   Draws: {score['draw']}", True, (200, 200, 220)
    )
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 82))


def draw_footer():
    pygame.draw.rect(screen, HUD_BG, (0, 720 - 0, WIDTH, 0))
    text = font_small.render("Press R to Restart  |  ESC to Quit", True, (180, 180, 200))
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT - 34))


def main():
    board = [None] * 9
    win_combo = None
    winner = None
    game_over = False
    score = {'X': 0, 'O': 0, 'draw': 0}
    ai_thinking = False
    ai_move_timer = 0
    running = True

    while running:
        clock.tick(60)
        mx, my = pygame.mouse.get_pos()
        hover_cell = None
        if 120 <= my < 120 + BOARD_SIZE and 0 <= mx < BOARD_SIZE:
            col = mx // CELL
            row = (my - 120) // CELL
            hover_cell = row * 3 + col

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    board = [None] * 9
                    win_combo = None
                    winner = None
                    game_over = False
                    ai_thinking = False
            elif event.type == pygame.MOUSEBUTTONDOWN and not game_over and not ai_thinking:
                if hover_cell is not None and board[hover_cell] is None:
                    board[hover_cell] = HUMAN
                    w, combo = check_winner(board)
                    if w:
                        winner, win_combo = w, combo
                        game_over = True
                        if w != "draw":
                            score[w] += 1
                        else:
                            score['draw'] += 1
                    else:
                        ai_thinking = True
                        ai_move_timer = pygame.time.get_ticks()

        if ai_thinking and not game_over:
            if pygame.time.get_ticks() - ai_move_timer > 400:
                move = best_move(board)
                if move is not None:
                    board[move] = AI
                w, combo = check_winner(board)
                if w:
                    winner, win_combo = w, combo
                    game_over = True
                    if w != "draw":
                        score[w] += 1
                    else:
                        score['draw'] += 1
                ai_thinking = False

        if game_over:
            if winner == "draw":
                status = "It's a Draw!"
            elif winner == HUMAN:
                status = "You Win! 🎉"
            else:
                status = "AI Wins!"
        elif ai_thinking:
            status = "AI is thinking..."
        else:
            status = "Your turn (X)"

        draw_hud(status, score)
        draw_board(board, hover_cell if not game_over else None, win_combo)
        draw_footer()
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
