from itertools import chain


# Добавление элемента в конец списка (копирование при записи)
def add_element_last(array_, element_):
    new_array = array_.copy()
    new_array.append(element_)
    return new_array


# Передаём правилу преобразования элемент и его номер, начиная с нуля
def map_with_index(items, transform):
    result = []
    for index, item in enumerate(items):
        result.append(transform(item, index))
    return result


# Объединяем группы в один список, сохраняя порядок элементов
def concat(groups):
    return list(chain.from_iterable(groups))
