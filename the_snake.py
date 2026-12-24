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
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)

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


class GameObject:
    """Создание игрового класса."""

    def __init__(self, position=(
            SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), body_color=None):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Заготовка метода для отрисовки обьекта."""
        raise NotImplementedError('Определите метод в дочернем классе')


class Apple(GameObject):
    """Создание дочернего класса."""

    def __init__(self, body_color=APPLE_COLOR, occupied_positions=()):
        super().__init__(body_color=body_color)
        self.randomize_position(occupied_positions)

    def randomize_position(self, occupied_positions=()):
        """Установка случайного положения яблока на игровом поле."""
        random_position_x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        random_position_y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (random_position_x, random_position_y)
        while self.position in occupied_positions:
            random_position_x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
            random_position_y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
            self.position = (random_position_x, random_position_y)

    def draw(self):
        """Отрисовка яблока на игровом поле."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Orange(Apple):
    """Создание дочернего класса."""

    def __init__(self, body_color=ORANGE_COLOR, occupied_positions=()):
        super().__init__(
            body_color=body_color, occupied_positions=occupied_positions)

    pass


class Snake(GameObject):
    """Создание дочернего класса."""

    def __init__(self, body_color=SNAKE_COLOR):
        super().__init__(body_color=body_color)
        self.reset()

    def get_head_position(self):
        """Получение позиции головы змеи."""
        return self.positions[0]

    def move(self):
        """Метод  установки новой позиции змеи и удаления хвоста."""
        header_position_x, header_position_y = self.get_head_position()
        direction_x, direction_y = self.direction
        new_position_x = (
            header_position_x + direction_x * GRID_SIZE) % SCREEN_WIDTH
        new_position_y = (
            header_position_y + direction_y * GRID_SIZE) % SCREEN_HEIGHT
        self.positions.insert(0, (new_position_x, new_position_y))
        self.last = self.positions[-1]
        if len(self.positions) > self.length:
            self.positions.pop()
        else:
            self.last = None

    def draw(self):
        """Метод отрисовки змеи."""
        for position in self.positions:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

    def reset(self):
        """Метод возвращения начальных позиций змеи."""
        self.length = 1
        self.positions = [self.position]
        self.direction = choice(DIRECTIONS)
        self.next_direction = None
        self.last = None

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
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions + [orange.position])
        elif snake.get_head_position() == orange.position:
            snake.length += 3
            orange.randomize_position(snake.positions + [apple.position])
        elif snake.get_head_position() in snake.positions[1:]:
            snake.reset()
        snake.draw()
        apple.draw()
        orange.draw()
        pygame.display.update()
    pygame.quit()


if __name__ == '__main__':
    main()
