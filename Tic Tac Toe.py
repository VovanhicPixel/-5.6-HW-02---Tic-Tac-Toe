# Существующие символы
from queue import PriorityQueue

PLAYER_SYMBOL = "-XO"
ROW_INDEX = "ABC"
COLUMN_INDEX = "123"

# Вывод игрового поля
def print_game_map(gm):
    for row in gm:
        for cell in row:
            print(PLAYER_SYMBOL[cell], end=" ")
        print()

# Фунция на проверку сыграна ли партия в ничью
def is_tie(gm):
    for row in gm:
        for cell in row:
            if cell == 0:
                return False
    return True
# Функция проверки победы игрока в разных ситуациях
def is_completed(gm):
    for row in gm:
        first = row[0]
        if first != 0:
            for cell in row[1:]:
                if cell != first:
                    break
            else:
                return True, first

    for j in range(len(gm[0])):
        first = gm[0][j]
        if first != 0:
            for i in range(1, len(gm)):
                if gm[i][j] != first:
                        break
            else:
                return True, first
# Проверка по диагонали
    diagonal = gm[0][0]
    if diagonal != 0:
        for i in range(len(gm)):
            if gm[i][i] != diagonal:
                    break
        else:
            return True, diagonal
# Проверка про обратной диагонали
    inv_diagonal = gm[0][len(gm) - 1]
    if inv_diagonal != 0:
        for i in range(len(gm)):
            if gm[i][len(gm) - i - 1] != inv_diagonal:
                break
        else:
            return True, inv_diagonal

    return is_tie(gm), 0
# Создание игрового поля
game_map = []
print("Игровое поле")
for _ in range(3):
    temp = []
    for _ in range(3):
        temp.append(0)
    game_map.append(temp)
# Правила
print("Формат ввода вашей позиции: A1")
print(f"Первый символ строка:", ",".join(ROW_INDEX))
print(f"Второй символ стоблец:", ",".join(COLUMN_INDEX))

current_player = 1
completed, who_won = False, 0

# Зацикленная проверка условий несоответсвия
while not completed:
    print_game_map(game_map)
# Ввод игроков
    player_input = input(f"Игрок №{current_player}, введите позицию: ")

    if len(player_input) != 2:
        print("Неверное количество символов. Формат: А1")
        continue
    player_row, player_column = player_input

    player_row = ROW_INDEX.find(player_row)
    if player_row == -1:
        print("Неверный номер ряда. Формат:", ",".join(ROW_INDEX))
        continue

    player_column = COLUMN_INDEX.find(player_column)
    if player_column == -1:
        print("Неверная цифра ряда. Формат:", ",".join(COLUMN_INDEX))
        continue

    if game_map[player_row][player_column] > 0:
        print("Эта ячейка уже занята, Выберете другую.")
        continue
    game_map[player_row][player_column] = current_player

    completed, who_won = is_completed(game_map)

# Смена игроков
    if current_player == 1:
        current_player = 2
    elif current_player == 2:
        current_player = 1
    else:
        print("Неверный номер игрока")
        exit(1)

# Результаты
if who_won != 0:
    print(f"Игрок №{who_won} победил!")
else:
    print("Игра завершилась ничьей")
