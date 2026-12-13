from functools import reduce

from init_glob_vars import *
from Brick import is_visible, make_brick
from lists import concat, map_with_index


# Отрисовка целых кирпичей уровня
def draw_bricks(level_bricks):
    for i in range(len(level_bricks)):
        if level_bricks[i].get_visible() == 1:
            level_bricks[i].draw()


# Чтение уровней из файла (один раз при запуске)
def load_levels(file_name_):
    lines = open(file_name_).readlines()
    levels = []
    for i in range(len(lines)):
        levels.append(parse_level(lines[i]))
    return levels


# Строка из файла -> матрица кодов кирпичей
def parse_level(line_):
    return ast.literal_eval(line_)


def is_nonempty(cell):
    code, _, _ = cell
    return code != 0


# Сохраняем исходные координаты до отбора непустых ячеек
def row_to_cells(row, y):
    def make_cell(code, x):
        return (code, x, y)

    cells = map_with_index(row, make_cell)
    return list(filter(is_nonempty, cells))


def brick_from_cell(cell):
    code, x, y = cell
    return make_brick(code, x, y)


# Создание кирпичей по матрице уровня
def make_level_bricks(level_):
    rows = map_with_index(level_, row_to_cells)
    cells = concat(rows)
    bricks = map(brick_from_cell, cells)
    return list(bricks)


def increment_count(acc, brick):
    return acc + 1


# Количество целых кирпичей
def count_visible_bricks(level_bricks):
    visible = filter(is_visible, level_bricks)
    return reduce(increment_count, visible, 0)


# Уровень пройден, если осталось меньше 10 кирпичей
def is_level_win(level_bricks):
    return count_visible_bricks(level_bricks) < 10
