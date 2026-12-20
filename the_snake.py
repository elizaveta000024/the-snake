from random import choice, randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
DIRECTIONS = [UP, DOWN, LEFT, RIGHT]

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Цвет апельсина
ORANGE_COLOR = (255, 128, 0)


# Скорость движения змейки:
SPEED = 6

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


# Тут опишите все классы игры.
class GameObject:
    """Создание игрового класса."""

    def __init__(self, position=(
            SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), body_color=None):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Заготовка метода для отрисовки обьекта."""
        pass


class Apple(GameObject):
    """Создание дочернего класса."""

    def __init__(self, body_color=APPLE_COLOR):
        super().__init__(body_color)
        self.body_color = APPLE_COLOR
        self.position = self.randomize_position()

    def randomize_position(self):
        """Установка случайного положения яблока на игровом поле."""
        random_position_x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        random_position_y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (random_position_x, random_position_y)
        return self.position

    def draw(self):
        """Отрисовка яблока на игровом поле."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Orange(GameObject):
    """Создание дочернего класса."""

    def __init__(self, body_color=ORANGE_COLOR):
        super().__init__(body_color)
        self.body_color = ORANGE_COLOR
        self.position = self.randomize_position()

    def randomize_position(self):
        """Установка случайного положения яблока на игровом поле."""
        random_position_x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        random_position_y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (random_position_x, random_position_y)
        return self.position

    def draw(self):
        """Отрисовка апельсина на игровом поле."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """Создание дочернего класса."""

    def __init__(self, body_color=SNAKE_COLOR):
        super().__init__(body_color=body_color)
        self.body_color = SNAKE_COLOR
        self.length = 1
        self.positions = [self.position]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def get_head_position(self):
        """Получение позиции головы змеи."""
        return self.positions[0]

    def move(self):
        """Метод  установки новой позиции змеи и удаления хвоста."""
        position_one, position_two = self.get_head_position()
        direction_one, direction_two = self.direction
        new_position_x = (
            position_one + direction_one * GRID_SIZE) % SCREEN_WIDTH
        new_position_y = (
            position_two + direction_two * GRID_SIZE) % SCREEN_HEIGHT
        self.positions = [(new_position_x, new_position_y)] + self.positions
        self.last = self.positions[-1]
        if len(self.positions) > self.length:
            self.positions.pop()
        else:
            self.last = None

    def draw(self):
        """Метод отрисовки змеи."""
        for position in self.positions[:-1]:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)
    # Отрисовка головы змейки
        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)
    # Затирание последнего сегмента
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def reset(self):
        """Метод возвращения начальных позиций змеи."""
        self.length = 1
        self.positions = [self.position]
        self.direction = choice(DIRECTIONS)

    def update_direction(self):
        """Метод обновления направления после нажатия на кнопку."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None


def handle_keys(game_object):
    """Функция обработки дейсвий пользователя."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Главная функция запуска игры."""
    # Инициализация PyGame:
    pygame.init()
    running = True
    # Экземпляры классов.
    apple = Apple()
    snake = Snake()
    orange = Orange()

    while running:
        clock.tick(SPEED)
        # Основная логика игры.
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        screen.fill(BOARD_BACKGROUND_COLOR)
        if snake.positions[0] == apple.position:
            snake.length += 1
            apple.randomize_position()
        if snake.positions[0] == orange.position:
            snake.length += 3
            orange.randomize_position()
        if apple.position == orange.position:
            orange.randomize_position()
        if snake.positions[0] in snake.positions[1:]:
            screen.fill(BOARD_BACKGROUND_COLOR)
            snake.reset()
        snake.draw()
        apple.draw()
        orange.draw()
        pygame.display.update()
    pygame.quit()


if __name__ == '__main__':
    main()
