import pygame             #makes the game window, movement, graphics
import random             #generates random food position
import sys                #used to exit the game properly

pygame.init()             #Starts all pygame modules (must for any game)

# Screen
width, height = 600, 400       #Creates a 600x400 game window
screen = pygame.display.set_mode((width, height))           #Sets title of window
pygame.display.set_caption("PRO Snake Game")        

# Colors
black = (0, 0, 0)     #background
green = (0, 255, 0)   #snake
red = (255, 0, 0)     #food
white = (255, 255, 255)  #text

font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 40)

clock = pygame.time.Clock()

# ---------------- START SCREEN ----------------
def start_screen():
    while True:
        screen.fill(black)
        title = big_font.render("SNAKE GAME", True, green)
        start = font.render("Press SPACE to Start", True, white)

        screen.blit(title, (180, 120))
        screen.blit(start, (190, 200))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return

# ---------------- GAME LOOP ----------------
def game():
    snake_pos = [100, 50]
    snake_body = [[100, 50]]
    direction = "RIGHT"

    food_pos = [
        random.randrange(0, width // 10) * 10,
        random.randrange(0, height // 10) * 10
    ]

    score = 0

    running = True
    while running:
        screen.fill(black)

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

        # Move snake
        if direction == "UP":
            snake_pos[1] -= 10
        elif direction == "DOWN":
            snake_pos[1] += 10
        elif direction == "LEFT":
            snake_pos[0] -= 10
        elif direction == "RIGHT":
            snake_pos[0] += 10

        snake_body.append(list(snake_pos))

        # Food eating
        if snake_pos == food_pos:
            score += 1
            food_pos = [
                random.randrange(0, width // 10) * 10,
                random.randrange(0, height // 10) * 10
            ]
        else:
            snake_body.pop(0)

        # Self collision
        for block in snake_body[:-1]:
            if block == snake_pos:
                return score

        # Draw snake
        for block in snake_body:
            pygame.draw.rect(screen, green, pygame.Rect(block[0], block[1], 10, 10))

        # Draw food
        pygame.draw.rect(screen, red, pygame.Rect(food_pos[0], food_pos[1], 10, 10))

        # Score UI
        score_text = font.render(f"Score: {score}", True, white)
        screen.blit(score_text, (10, 10))

        pygame.display.update()
        clock.tick(10)

# ---------------- GAME OVER SCREEN ----------------
def game_over(score):
    while True:
        screen.fill(black)

        text = big_font.render("GAME OVER", True, red)
        score_text = font.render(f"Score: {score}", True, white)
        restart = font.render("Press R to Restart or Q to Quit", True, white)

        screen.blit(text, (180, 120))
        screen.blit(score_text, (230, 180))
        screen.blit(restart, (120, 230))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# ---------------- MAIN ----------------
while True:
    start_screen()
    score = game()
    game_over(score)