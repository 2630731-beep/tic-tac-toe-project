import pygame as pg
import sys

# 1. INITIAL SETTINGS


pg.init()

WIDTH = 400
HEIGHT = 400
STATUS_HEIGHT = 100

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

XO = 'x'
winner = None
draw = False

board = [[None] * 3 for i in range(3)]

screen = pg.display.set_mode(
    (WIDTH, HEIGHT + STATUS_HEIGHT)
)

pg.display.set_caption("Tic Tac Toe")

clock = pg.time.Clock()



# 2. DRAW GAME BOARD

def draw_board():

    screen.fill(WHITE)

    # Vertical lines
    pg.draw.line(screen, BLACK,
                 (WIDTH // 3, 0),
                 (WIDTH // 3, HEIGHT), 7)

    pg.draw.line(screen, BLACK,
                 (WIDTH * 2 // 3, 0),
                 (WIDTH * 2 // 3, HEIGHT), 7)

    # Horizontal lines
    pg.draw.line(screen, BLACK,
                 (0, HEIGHT // 3),
                 (WIDTH, HEIGHT // 3), 7)

    pg.draw.line(screen, BLACK,
                 (0, HEIGHT * 2 // 3),
                 (WIDTH, HEIGHT * 2 // 3), 7)

    draw_status()



# 3. DISPLAY STATUS

def draw_status():

    if winner is not None:
        message = winner.upper() + " Won!"

    elif draw:
        message = "Game Draw!"

    else:
        message = XO.upper() + "'s Turn"

    # Status bar
    pg.draw.rect(screen, BLACK,
                 (0, HEIGHT, WIDTH, STATUS_HEIGHT))

    font = pg.font.Font(None, 35)

    text = font.render(message, True, WHITE)

    text_rect = text.get_rect(
        center=(WIDTH // 2, HEIGHT + 50)
    )

    screen.blit(text, text_rect)

    pg.display.update()


# 4. CHECK WINNER

def check_win():

    global winner, draw

    # Check rows
    for row in range(3):

        if (board[row][0] is not None and
            board[row][0] == board[row][1] ==
            board[row][2]):

            winner = board[row][0]
            draw_status()
            return

    # Check columns
    for col in range(3):

        if (board[0][col] is not None and
            board[0][col] == board[1][col] ==
            board[2][col]):

            winner = board[0][col]
            draw_status()
            return

    # First diagonal
    if (board[0][0] is not None and
        board[0][0] == board[1][1] ==
        board[2][2]):

        winner = board[0][0]
        draw_status()
        return

    # Second diagonal
    if (board[0][2] is not None and
        board[0][2] == board[1][1] ==
        board[2][0]):

        winner = board[0][2]
        draw_status()
        return

    # Check draw
    if all(board[row][col] is not None
           for row in range(3)
           for col in range(3)):

        draw = True

    draw_status()



# 5. DRAW X AND O


def drawXO(row, col):

    global XO

    # Find center of box
    center_x = col * (WIDTH // 3) + WIDTH // 6
    center_y = row * (HEIGHT // 3) + HEIGHT // 6

    # Draw X


    if XO == 'x':

        pg.draw.line(
            screen, RED,
            (center_x - 35, center_y - 35),
            (center_x + 35, center_y + 35), 8
        )

        pg.draw.line(
            screen, RED,
            (center_x + 35, center_y - 35),
            (center_x - 35, center_y + 35), 8
        )

        board[row][col] = 'x'
        XO = 'o'

    # Draw O
    else:

        pg.draw.circle(
            screen, BLUE,
            (center_x, center_y), 35, 8
        )

        board[row][col] = 'o'
        XO = 'x'

    pg.display.update()

 
# 6. MOUSE CLICK


def user_click():

    x, y = pg.mouse.get_pos()

    # Ignore status bar
    if y >= HEIGHT:
        return

    # Find row and column
    col = int(x // (WIDTH / 3))
    row = int(y // (HEIGHT / 3))

    # Check empty box
    if board[row][col] is None:

        drawXO(row, col)

        check_win()



# 7. RESET GAME


def reset_game():

    global board, winner, XO, draw

    XO = 'x'
    winner = None
    draw = False

    board = [[None] * 3 for i in range(3)]

    draw_board()



# 8. MAIN GAME LOOP


draw_board()

while True:

    for event in pg.event.get():

        # Close game
        if event.type == pg.QUIT:

            pg.quit()
            sys.exit()

        # Mouse click
        elif event.type == pg.MOUSEBUTTONDOWN:

            if winner is None and draw is False:

                user_click()

            else:

                reset_game()

    pg.display.update()

    clock.tick(30)
