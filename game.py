import random


# ==================== КЛАССЫ ИГРОВЫХ ОБЪЕКТОВ ====================

class GameObject:
    """Базовый класс любого объекта на карте: координаты и символ."""
    SYMBOL = "?"

    def __init__(self, x, y):
        self.x = x
        self.y = y

    @property
    def position(self):
        return (self.x, self.y)


class Gold(GameObject):
    """Кучка золота: случайное количество монет от 1 до 10."""
    SYMBOL = "G"

    def __init__(self, x, y):
        super().__init__(x, y)
        self._amount = random.randint(1, 10)

    @property
    def amount(self):
        return self._amount


class Enemy(GameObject):
    """Базовый враг. Дочерние классы задают урон и награду."""
    SYMBOL = "E"
    NAME = "Враг"
    DAMAGE = 0
    REWARD = 0

    def attack(self, player):
        """Полиморфный метод: каждый враг наносит свой урон."""
        player.lose_lives(self.DAMAGE)


class Goblin(Enemy):
    NAME = "Гоблин"
    DAMAGE = 1
    REWARD = 3
    SYMBOL = "g"


class Skeleton(Enemy):
    NAME = "Скелет"
    DAMAGE = 2
    REWARD = 5
    SYMBOL = "s"


class Orc(Enemy):
    NAME = "Орк"
    DAMAGE = 3
    REWARD = 10
    SYMBOL = "o"


class ExitCell(GameObject):
    """Выход из подземелья. На карте не отображается — его нужно искать."""
    SYMBOL = "X"


# ==================== ИГРОК ====================

class Player(GameObject):
    SYMBOL = "@"

    def __init__(self, name, x, y):
        super().__init__(x, y)
        self._name = name
        self._lives = 5
        self._gold = 0
        self._steps = 0
        self._enemies_defeated = 0

    @property
    def name(self):
        return self._name

    @property
    def lives(self):
        return self._lives

    @property
    def gold(self):
        return self._gold

    @property
    def steps(self):
        return self._steps

    @property
    def enemies_defeated(self):
        return self._enemies_defeated

    @property
    def is_alive(self):
        return self._lives > 0

    def move(self, dx, dy):
        """Успешный шаг: сдвиг и счётчик шагов."""
        self.x += dx
        self.y += dy
        self._steps += 1

    def add_gold(self, amount):
        self._gold += max(0, amount)

    def lose_lives(self, damage):
        self._lives = max(0, self._lives - damage)

    def defeat_enemy(self):
        self._enemies_defeated += 1


# ==================== КАРТА ====================

class GameMap:
    """Карта 50x50. В objects лежат только золото, враги и выход.
    Игрок хранится отдельно, чтобы object_at() возвращал то, что в клетке."""

    SIZE = 50

    def __init__(self):
        self.size = self.SIZE
        self.objects = {}  # (x, y) -> объект
        self._generate()

    def _free_cell(self):
        """Случайная клетка, на которой ещё нет объекта."""
        while True:
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            if (x, y) not in self.objects:
                return x, y

    def _generate(self):
        # игрок хранится отдельно — НЕ в objects
        self.player = Player(self._ask_name(), *self._free_cell())

        self.exit_cell = ExitCell(*self._free_cell())
        self.objects[self.exit_cell.position] = self.exit_cell

        enemy_types = [Goblin, Skeleton, Orc]
        for _ in range(12):
            enemy = random.choice(enemy_types)(*self._free_cell())
            self.objects[enemy.position] = enemy

        for _ in range(15):
            gold = Gold(*self._free_cell())
            self.objects[gold.position] = gold

    @staticmethod
    def _ask_name():
        name = input("Введите имя игрока: ").strip()
        return name if name else "Безымянный"

    def in_bounds(self, x, y):
        return 0 <= x < self.size and 0 <= y < self.size

    def object_at(self, x, y):
        return self.objects.get((x, y))

    def remove(self, obj):
        self.objects.pop(obj.position, None)

    def move_player(self, dx, dy):
        """Пытаемся сделать шаг. True — шаг удался."""
        nx, ny = self.player.x + dx, self.player.y + dy
        if not self.in_bounds(nx, ny):
            print("Там стена подземелья — дальше не пройти!")
            return False
        self.player.move(dx, dy)
        return True

    def distance_to_exit(self):
        px, py = self.player.position
        ex, ey = self.exit_cell.position
        return abs(px - ex) + abs(py - ey)

    def render(self):
        """Выводит карту. Выход не показываем — игроку его нужно найти."""
        grid = [["." for _ in range(self.size)] for _ in range(self.size)]

        # расставляем объекты карты (кроме выхода)
        for (x, y), obj in self.objects.items():
            if not isinstance(obj, ExitCell):
                grid[y][x] = obj.SYMBOL

        # игрок рисуется поверх всего
        px, py = self.player.position
        grid[py][px] = Player.SYMBOL

        # рамка из символов для наглядности
        border = "#" * (self.size + 2)
        lines = [' '.join(border)]
        for row in grid:
            lines.append("# " + " ".join(row) + " #")
        lines.append(' '.join(border))

        print("\n".join(lines))
        print("Легенда: @ — вы, G — золото, g — гоблин, s — скелет, o — орк, . — пусто")


# ==================== ИГРОВОЙ ДВИЖОК ====================

class Game:
    """Управляет игровым циклом, командами и завершением."""

    MOVES = {
        "w": (0, -1),
        "s": (0, 1),
        "a": (-1, 0),
        "d": (1, 0),
    }

    def __init__(self):
        self.game_map = GameMap()
        self.player = self.game_map.player
        self.prev_distance = self.game_map.distance_to_exit()

    def run(self):
        print("\nДобро пожаловать в подземелье! Цель — найти выход и собрать золото.")
        print("Управление: w (вверх), s (вниз), a (влево), d (вправо), exit (выход).")
        print("Карта обновляется после каждого шага. Выход скрыт — ищите его по подсказкам!\n")

        self.game_map.render()
        print(f"Жизней: {self.player.lives}, золота: {self.player.gold}\n")

        while True:
            command = input("Ваша команда: ").strip().lower()

            if command == "exit":
                self.finish("Вы вышли из игры по команде exit")
                return
            if command not in self.MOVES:
                print("Неизвестная команда. Используйте w, s, a, d или exit.")
                continue

            if not self.game_map.move_player(*self.MOVES[command]):
                continue  # неудачный шаг не считается

            self.check_cell()

            if not self.player.is_alive:
                self.finish("Поражение")
                return
            if self.player.position == self.game_map.exit_cell.position:
                self.finish("Победа")
                return

            self.game_map.render()
            self.hint_direction()

    def check_cell(self):
        """Проверяем содержимое новой клетки: золото или враг."""
        obj = self.game_map.object_at(self.player.x, self.player.y)
        if isinstance(obj, Gold):
            self.player.add_gold(obj.amount)
            print(f"Вы нашли {obj.amount} золотых монет!")
            print(f"Всего золота: {self.player.gold}")
            self.game_map.remove(obj)
        elif isinstance(obj, Enemy):
            print(f"На вас напал {obj.NAME}!")
            obj.attack(self.player)
            if self.player.is_alive:
                self.player.add_gold(obj.REWARD)
                self.player.defeat_enemy()
                print(f"Вы победили {obj.NAME}!")
                print(f"Награда: {obj.REWARD} монет. Всего золота: {self.player.gold}")
                self.game_map.remove(obj)
            else:
                print(f"{obj.NAME} оказался сильнее...")

    def hint_direction(self):
        dist = self.game_map.distance_to_exit()
        if dist < self.prev_distance:
            print("Вы стали ближе к выходу!")
        elif dist > self.prev_distance:
            print("Вы отдалились от выхода...")
        else:
            print("Вы не изменили расстояние до выхода.")
        self.prev_distance = dist
        print(f"Жизней: {self.player.lives}, золота: {self.player.gold}, шагов: {self.player.steps}")

    def finish(self, result):
        print("\n" + "=" * 29)
        print("       ИГРА ЗАВЕРШЕНА")
        print("=" * 29)
        print()
        if result == "Победа":
            print("Результат: Победа! Вы нашли выход!")
        elif result == "Поражение":
            print("Результат: Поражение... Жизни закончились")
        else:
            print(f"Результат: игра прервана ({result})")
        print()
        print(f"Имя игрока: {self.player.name}")
        print(f"Осталось жизней: {self.player.lives}")
        print(f"Собрано золота: {self.player.gold}")
        print(f"Сделано шагов: {self.player.steps}")
        print(f"Побеждено врагов: {self.player.enemies_defeated}")
        print()
        print("=" * 29)


if __name__ == "__main__":
    Game().run()


