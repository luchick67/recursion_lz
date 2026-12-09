def pascal_triangle(n):  # Рекурсивная функция построения треугольника до n-го уровня
    if n <= 0:
        return []
    if n == 1:  # Базовый случай: возвращаем вершину треугольника (первый ряд)
        return [[1]]
    triangle = pascal_triangle(n - 1)  # Рекурсивно строим треугольник для n - 1 уровней
    prev_row = triangle[-1]  # Берем последний готовый ряд для расчета следующего
    new_row = [1]  # Каждый ряд начинается с единицы
    for i in range(len(prev_row) - 1):  # Складываем пары соседних чисел из прошлого ряда
        new_row.append(prev_row[i] + prev_row[i + 1])
    new_row.append(1)  # Завершаем новый ряд единицей
    triangle.append(new_row)  # Добавляем сформированный ряд в общий список
    return triangle
n = int(input("Введите количество уровней: "))
print(pascal_triangle(n))