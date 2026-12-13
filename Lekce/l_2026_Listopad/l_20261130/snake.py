"""Jednoducha hra Snake vytvorena pomoci knihovny Pygame.

Okno je rozdelene na horni stavovy pruh a hraci plochu. Kazdy herni krok
presune hlavu hada o jednu dlazdicovou bunku.
"""

import pygame
import random


# Rozmery hraciho okna. Hra pouziva pevnou velikost jedne bunky.
WIDTH = 720
HEIGHT = 480
BAR_HEIGHT = 52
FPS = 10
BIT_SIZE = 20

# RGB barvy pouzite pri vykreslovani.
FOOD_COLOR = (243, 139, 168)
TEXT_COLOR = (205, 214, 244)
bg_color = (30, 10, 30)
BAR_COLOR = (24, 24, 37)
body_color = (200, 0, 0)
head_color = (220, 0, 0)


class SnakeGame:
    """Spravuje stav hry, vstupy, pohyb, kolize a vykreslovani."""

    def __init__(self) -> None:
        """Inicializuje Pygame, okno, pismo, casovac a prvni hru."""
        pygame.init()
        pygame.display.set_caption("Snake - Pygame")

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT + BAR_HEIGHT))

        self.clock = pygame.time.Clock()
        self.running = True
        self.best_score = 0
        self.new_game()
        self.font_title = pygame.font.SysFont("Segoe UI", 34, bold=True)
        self.font_info = pygame.font.SysFont("Segoe UI", 16)
        self.font_points = pygame.font.SysFont("Segoe UI", 19, bold=True)

    def change_direction(self, new_direction: str) -> None:
        """Nastavi novy smer, pokud by neposlel hada rovnou do jeho tela."""
        opposite_directions = {
            "up": "down",
            "down": "up",
            "left": "right",
            "right": "left",
        }
        if opposite_directions.get(new_direction) != self.direction:
            self.next_direction = new_direction

    def get_input(self) -> None:
        """Zpracuje zavreni okna, klavesy pohybu a restart po Game Over."""
        direction_keys = {
            pygame.K_UP: "up",
            pygame.K_w: "up",
            pygame.K_DOWN: "down",
            pygame.K_s: "down",
            pygame.K_LEFT: "left",
            pygame.K_a: "left",
            pygame.K_RIGHT: "right",
            pygame.K_d: "right",
        }

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key in direction_keys:
                    self.change_direction(direction_keys[event.key])
                elif event.key in (pygame.K_SPACE, pygame.K_r) and self.game_over:
                    self.new_game()

    def step(self) -> None:
        """Provede jeden herni krok: pohyb, test kolizi a sebrani jidla."""
        if self.game_over:
            return
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]

        # Presmerovani smeru na posun souradnic o jednu dlazdicovou bunku.
        moves = {
            "up": (0, -BIT_SIZE),
            "down": (0, BIT_SIZE),
            "left": (-BIT_SIZE, 0),
            "right": (BIT_SIZE, 0),
        }
        move_x, move_y = moves[self.direction]
        new_head = (head_x + move_x, head_y + move_y)

        # Hada zastavi kolize se stenou nebo jeho vlastnim telem.
        collision_wall = not (0 <= new_head[0] < WIDTH and 0 <= new_head[1] < HEIGHT)
        grows = new_head == self.food
        body_for_check = self.snake if grows else self.snake[:-1]
        collision_self = new_head in body_for_check

        if collision_wall or collision_self:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        if grows:
            # Pochazeni jidla zvysi skore. Had si pri tomto kroku ponecha ocas.
            self.score += 1
            if self.score > self.best_score:
                self.best_score = self.score

            # Pri dosazeni urcitych nahodnych hodnot se meni barva hada.
            body_red = 200 + random.randint(-5, 5) * self.score
            head_red = 220 + random.randint(-5, 5) * self.score
            body_blue = 200 + random.randint(-5, 5) * self.score
            head_blue = 220 + random.randint(-5, 5) * self.score
            body_green = 200 + random.randint(-5, 5) * self.score
            head_green = 220 + random.randint(-5, 5) * self.score
            snake_random = random.randint(0, self.best_score)
            if snake_random == 5:
                self.body_color = (max(0, min(255, body_red)), 0, 0)
                self.head_color = (max(0, min(255, head_red)), 0, 0)
            elif snake_random == 10:
                self.body_color = (0, max(0, min(255, body_green)), 0)
                self.head_color = (0, max(0, min(255, head_green)), 0)
            elif snake_random == 15:
                self.body_color = (0, 0, max(0, min(255, body_blue)))
                self.head_color = (0, 0, max(0, min(255, head_blue)))
            self.food = self.create_food()
        else:
            # Bez jidla se posledni segment odebere, aby se had neposouval do delky.
            self.snake.pop()

    def draw(self) -> None:
        """Nakresli stavovy pruh, jidlo, hada a popis Game Over."""
        self.screen.fill(bg_color)

        pygame.draw.rect(self.screen, BAR_COLOR, (0, 0, WIDTH, BAR_HEIGHT))
        text_score = self.font_points.render(
            f"Score: {self.score}  |  Best: {self.best_score}  |  head: {self.head_color}  |  body: {self.body_color}",
            True,
            TEXT_COLOR,
        )
        placement_score = text_score.get_rect(center=(WIDTH // 2, BAR_HEIGHT // 2))
        self.screen.blit(text_score, placement_score)
        food_x, food_y = self.food
        middle_food = (
            food_x + BIT_SIZE // 2,
            food_y + BIT_SIZE // 2 + BAR_HEIGHT,
        )
        pygame.draw.circle(
            self.screen,
            FOOD_COLOR,
            middle_food,
            BIT_SIZE // 2 - 2,
        )
        for order, (x, y) in enumerate(self.snake):
            color = self.head_color if order == 0 else self.body_color
            pygame.draw.rect(self.screen, color, (x, y + BAR_HEIGHT, BIT_SIZE, BIT_SIZE))

        if self.game_over:
            title = self.font_title.render("GAME OVER", True, FOOD_COLOR)
            info = self.font_info.render(
                "Stiskni MEZERNÍK nebo R pro novou hru",
                True,
                TEXT_COLOR,
            )
            middle_y = HEIGHT // 2
            self.screen.blit(title, title.get_rect(center=(WIDTH // 2, middle_y - 18 + BAR_HEIGHT)))
            self.screen.blit(info, info.get_rect(center=(WIDTH // 2, middle_y + 22 + BAR_HEIGHT)))
        
        pygame.display.flip()

    def run(self) -> None:
        """Spusti hlavni herni smycku a po jejim ukonceni zavre Pygame."""
        try:
            while self.running:
                self.get_input()
                self.step()
                self.draw()
                self.clock.tick(FPS)
        finally:
            pygame.quit()
    
    def new_game(self) -> None:
        """Obnovi pocatecni hada, skore, smer, barvy a pozici jidla."""
        default_x = WIDTH // 2
        default_y = HEIGHT // 2

        self.score = 0
        self.snake = [
            (default_x, default_y),
            (default_x - BIT_SIZE, default_y),
            (default_x - 2 * BIT_SIZE, default_y),
        ]
        self.direction = "right"
        self.next_direction = "right"
        self.game_over = False
        self.body_color = body_color
        self.head_color = head_color
        self.food= self.create_food()

    def create_food(self) -> tuple[int, int]:
        """Vybere nahodne volna policko mimo tele hada; vrati jeho pixelove souradnice."""
        columns = WIDTH // BIT_SIZE
        rows = HEIGHT // BIT_SIZE
        occupied = set(self.snake)
        free_spaces = [
            (x * BIT_SIZE, y * BIT_SIZE)
            for x in range(columns)
            for y in range(rows)
            if (x * BIT_SIZE, y * BIT_SIZE) not in occupied
        ]
        return random.choice(free_spaces) if free_spaces else (0, 0)


def main() -> None:
    """Vytvori instanci hry a spusti hlavni smycku."""
    game = SnakeGame()
    game.run()

if __name__ == "__main__":
    main()
