def convert_to_base(number, base):  # Рекурсивная функция перевода числа в систему счисления base
    digits = '0123456789ABCDEF'  # Алфавит символов для систем с основанием от 2 до 16
    if number < base:  # Если число меньше основания, возвращаем соответствующий символ по индексу
        return digits[number]
    return convert_to_base(number // base, base) + digits[number % base]  # Делим нацело и дописываем символ остатка

number = int(input('Введите число: '))
base = int(input('В какую систему счисления перевести?: '))
print(convert_to_base(number, base))