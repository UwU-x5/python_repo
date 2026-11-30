import pygame

WIDTH = 720
HEIGHT = 480
FPS = 10
BIT_SIZE = 20

bg_color = (30, 10, 30)
body_color = (0, 255, 0)
head_color = (0, 200, 0)

class SnakeGame:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Snake - Pygame")

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))

        self.clock = pygame.time.Clock()
        self.running = True
        self.new_game()

    def get_input(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

    def draw(self) -> None:
        self.screen.fill(bg_color)
        for order, (x, y) in enumerate(self.snake):
            color = head_color if order == 0 else body_color
            pygame.draw.rect(self.screen, color, (x, y, BIT_SIZE, BIT_SIZE))
        pygame.display.flip()

    def run(self) -> None:
        try:
            while self.running:
                self.get_input()
                self.draw()
                self.clock.tick(FPS)
        finally:
            pygame.quit()
    
    def new_game(self) -> None:
        default_x = WIDTH // 2
        default_y = HEIGHT // 2

        self.snake = [
            (default_x, default_y),
            (default_x - BIT_SIZE, default_y),
            (default_x - 2 * BIT_SIZE, default_y),
        ]

    

def main():
    game = SnakeGame()
    game.run()

if __name__ == "__main__":
    main()
