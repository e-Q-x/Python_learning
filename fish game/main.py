import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Рыбалка: закинь удочку!")

font = pygame.font.SysFont(None, 36)

clock = pygame.time.Clock()

# Время ожидания поклевки
bite_time = 0
bite_timer = 0
fish_caught = False
fishing = False  # идет закидывание
reeling = False  # тянем рыбу

score = 0


# Объявим рыбу
class Fish:
    def __init__(self):
        self.radius = 20
        self.x = random.randint(100, WIDTH - 100)
        self.y = random.randint(50, HEIGHT // 2)
        self.speed_x = random.choice([-3, 3])
        self.speed_y = random.choice([-3, 3])
        self.color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
        self.caught = False

    def move(self):
        if not self.caught:
            self.x += self.speed_x
            self.y += self.speed_y
            if self.x < self.radius or self.x > WIDTH - self.radius:
                self.speed_x *= -1
            if self.y < self.radius or self.y > HEIGHT // 2:
                self.speed_y *= -1

    def draw(self):
        if not self.caught:
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

    def is_near(self, point_x, point_y, range_):
        return math.hypot(self.x - point_x, self.y - point_y) <= range_


# Рыба по умолчанию
fish_list = [Fish() for _ in range(5)]

# Удочка и примитивное изображение
rod_pos = (WIDTH // 2, HEIGHT - 50)
rod_length = 0
max_rod_length = 200
rod_angle = -math.pi / 4  # угол закидывания

# Состояние игры
state = "idle"  # idle, casting, waiting, reeling

# Основной цикл
running = True
while running:
    screen.fill((70, 130, 180))  # фон — пруд (голубой)

    # Рисуем берег
    pygame.draw.rect(screen, (34, 139, 34), (0, HEIGHT - 50, WIDTH, 50))
    # Можно добавить деревья или воду

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if state == "idle":
                # Закидываем удочку
                state = "casting"
                rod_length = 0
            elif state == "waiting" and not fish_caught:
                # Тянем рыбу
                reeling = True
                state = "reeling"
            elif state == "reeling":
                # Завершить ловлю
                fish_caught = True
                state = "idle"

    # Обработка закидывания
    if state == "casting":  # закидываем удочку
        # Удочка закидывается
        rod_length += 10
        if rod_length >= max_rod_length:
            rod_length = max_rod_length
            # Через некоторое время (рандом) может клюнуть рыба
            if bite_time == 0:
                bite_time = random.randint(30, 120)  # через минуту — рыба
                bite_timer = 0
            state = "waiting"
    elif state == "waiting":
        # Ждем поклевки
        if bite_time != 0:
            bite_timer += 1
            if bite_timer >= bite_time:
                # Поклевка!
                # Можно анимацию или звук
                pass
        else:
            # Ну вдруг поклевка не случилась
            pass
        # В режиме ожидания мы можем показывает линию удочки
    elif state == "reeling":
        # Тянем рыбу — перемещаем её вовремя
        for fish in fish_list:
            if fish.caught:
                # Тянем рыбу к берегу
                fish.x += (rod_pos[0] - fish.x) * 0.1
                fish.y += (HEIGHT - 50 - fish.radius - fish.y) * 0.1
                if abs(fish.x - rod_pos[0]) < 5 and abs(fish.y - (HEIGHT - 50 - fish.radius)) < 5:
                    # Рыба поймана
                    score += 1
                    fish_list.remove(fish)
                    fish_list.append(Fish())
                    fish_caught = False
                    reeling = False
                    state = "idle"
        # Можно добавить эффект тягунья или анимацию
    elif state == "idle":
        # Можно ждет следующий рывок
        pass

    # Отрисовка удочки
    if state in ["casting", "waiting"]:
        # Удочка закинута, рисуем линию
        end_x = rod_pos[0] + rod_length * math.cos(rod_angle)
        end_y = rod_pos[1] + rod_length * math.sin(rod_angle)
        pygame.draw.line(screen, (139, 69, 19), rod_pos, (end_x, end_y), 3)
        # Можно добавить изображение удочки
    elif state == "reeling":
        # Показываем движение при тягке
        end_x = rod_pos[0] + rod_length * math.cos(rod_angle)
        end_y = rod_pos[1] + rod_length * math.sin(rod_angle)
        pygame.draw.line(screen, (139, 69, 19), rod_pos, (end_x, end_y), 3)

    # Если клюнуло
    if state == "waiting" and bite_time != 0 and bite_timer >= bite_time:
        # рыба клюет
        # Анимация клевки (например, мигание линии или рыбы)
        # Для простоты: рыба появляется и плавает
        # Можно реализовать появление рыбы
        if not any(fish.caught for fish in fish_list):
            # появляем новую рыбу
            new_fish = Fish()
            new_fish.x = rod_pos[0] + rod_length * math.cos(rod_angle)
            new_fish.y = rod_pos[1] + rod_length * math.sin(rod_angle)
            fish_list.append(new_fish)
        # Рыба клюет!
        # Можно заставить рыбу "бросаться" или что-то еще
        # И дать игроку время нажать для поймки
        # Или просто после поклевки плавно тянем рыбу
        # Пока оставим так
        pass

    # Отрисовка рыбы
    for fish in fish_list:
        fish.move()
        fish.draw()

    # Отображение очков
    text_score = font.render(f"Очки: {score}", True, (255, 255, 255))
    screen.blit(text_score, (10, 10))
    instruction = font.render("Моргай, чтобы закинуть! Клик — поймал!", True, (255, 255, 255))
    screen.blit(instruction, (10, 40))

    # Подсказки
    if state == "casting":
        info = font.render("Закинь удочку!", True, (255, 255, 255))
        screen.blit(info, (WIDTH // 2 - 100, HEIGHT - 80))
    elif state == "waiting":
        info = font.render("Ждем поклевку...", True, (255, 255, 255))
        screen.blit(info, (WIDTH // 2 - 100, HEIGHT - 80))
    elif state == "reeling":
        info = font.render("Тяни рыбу!", True, (255, 255, 255))
        screen.blit(info, (WIDTH // 2 - 100, HEIGHT - 80))
    else:
        info = font.render("Клик — закинь!", True, (255, 255, 255))
        screen.blit(info, (WIDTH // 2 - 80, HEIGHT - 80))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()