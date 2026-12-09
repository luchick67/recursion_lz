def permutations(listik):  # Рекурсивная функция генерации всех перестановок списка
    if len(listik) <= 1:  # Базовый случай: для 0 или 1 элемента перестановка только одна
        return [listik[:]]
    result = []  # Список для хранения всех готовых перестановок
    for i in range(len(listik)):  # По очереди выбираем каждый элемент как первый
        first = listik[i]  # Текущий фиксированный элемент
        wofirst = listik[:i] + listik[i + 1:]  # Список из всех оставшихся элементов
        for j in permutations(wofirst):  # Рекурсивно находим перестановки для остатка
            result.append([first] + j)  # Ставим текущий элемент в начало каждой перестановки
    return result

listik = list(map(int, input("Введите числа через пробел: ").split()))
print(permutations(listik))