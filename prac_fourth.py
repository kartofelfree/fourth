import numpy
import random


"""А теперь попробуйте разобраться в этом чудо-коде 😈😈😈"""



def set_array_sizes():
    """Задаёт размеры массива"""
    try:
        lines = int(input('\nВведите количество строк: '))
        if lines<=0:
            raise ValueError
        columns = int(input('Введите количество столбцов: '))
        if columns<=0:
            raise ValueError
        print('Вы задали размеры массива.\n')
        return lines, columns
    except ValueError:
        print('Количество должно быть целым числом.\n')


def create_array(array_sizes):
    """Создаёт массив выбранным способом"""
    array = numpy.zeros(array_sizes)
    variant_choice = input(
        '\nКак вы хотите создать массив?\n'
        '1 - вручную;\n'
        '2 - автоматически;\n'
        '3 - вернуться назад.\n'
    )
    if variant_choice == '3':
        return None
    for line_index in range(array_sizes[0]):
        for column_index in range(array_sizes[1]):
            try:
                if variant_choice == '1':
                        number = int(input('Введите число: '))
                elif variant_choice == '2':
                    number = random.randrange(101)
                else:
                    print('Неизвестная команда.\n')
                    return None
                array[line_index][column_index] = number
            except ValueError:
                print('Число должно быть целым.\n')
    print('Вы создали массив.\n')
    return array


def display_negative_element_index(array, array_sizes):
    """Выводит на экран индексы отрицательных элементов массива"""
    elements_index = []
    for line_index in range(array_sizes[0]):
        for column_index in range(array_sizes[1]):
            if array[line_index][column_index] < 0:
                element_index = [line_index, column_index]
                elements_index.append(element_index)
    return f'\nИндексы отрицательных элементов массива: {elements_index}\n'


def multiples_of_5_index(array, array_sizes):
    """Выводит на экран элементы, кратные 5, и их индексы"""
    elements_index = []
    elements = []
    for line_index in range(array_sizes[0]):
        for column_index in range(array_sizes[1]):
            if array[line_index][column_index] % 5 == 0:
                element_index = [line_index, column_index]
                elements_index.append(element_index)
                elements.append(int(array[line_index][column_index]))
    result = dict(zip(elements, elements_index))
    return f'\nИндексы элементов, кратных 5: {result}\n'


def positive_elements_above_diagonal(array, array_sizes):
    """Выводит количество положительный элементов массива,
    расположенных выше главной диагонали"""
    count = 0
    for line_index in range(array_sizes[0]):
        for column_index in range(array_sizes[1]):
            if (
                line_index < column_index
                and array[line_index][column_index] > 0
            ):
                count += 1
    return (
        f'\nКоличество положительных элементов, '
        f'расположенных выше главной диагонали: {count}\n'
    )


def swap_first_last_column(array, array_sizes):
    """Меняет местами первый и последний столбец массива"""
    for line_index in range(array_sizes[0]):
        array[line_index][0], array[line_index][-1] = (
            array[line_index][-1], array[line_index][0]
        )
    return (
        f'\nМассив, у которого поменяли местами '
        f'первый и последний столбец:\n{array}\n'
    )


def sum_positive_elements_without_zero(array, array_sizes):
    """Выводит на экран сумму положительных элементов массива,
    расположенных в строках, не содержащих нулевых элементов"""
    elements_sum = 0
    for line_index in range(array_sizes[0]):
        count = 0
        for column_index in range(array_sizes[1]):
            if array[line_index][column_index] == 0:
                count += 1
        if count == 0:
            for element in array[line_index]:
                if element > 0:
                    elements_sum += element
    return (
        f'\nСумма положительных элементов строк, '
        f'не содержащих нулевых элементов: {elements_sum}\n'
    )


def main():
    program_running = True
    while program_running:
        menu_choice = input(
            'Что вы хотите сделать?\n'
            '1 - задать размеры массива;\n'
            '2 - создать массив;\n'
            '3 - просмотреть созданный массив;\n'
            '4 - выполнить функцию;\n'
            '5 - выйти из программы.\n'
        )
        try:
            if menu_choice == '1':
                sizes = set_array_sizes()
            elif menu_choice == '2':
                array = create_array(sizes)
            elif menu_choice == '3':
                print(f'\nСозданный массив:\n{array}\n')
            elif menu_choice == '4':
                variant_choice = input(
                    '\nКакую функцию вы хотите выполнить?\n'
                    'a) напечатать индексы отрицательных элементов массива;\n'
                    'б) вывести на экран элементы массива, кратные 5, '
                    'и их индексы;\n'
                    'в) найти количество положительный элементов массива, '
                    'расположенных выше главной диагонали;\n'
                    'г) поменять местами первый и последний столбец;\n'
                    'д) вычислить сумму положительных элементов массива, '
                    'которые стоят в строках, не содержащих нулевых элементов.'
                    '\n'
                )
                if variant_choice.lower() == 'а':
                    print(display_negative_element_index(array, sizes))
                elif variant_choice.lower() == 'б':
                    print(multiples_of_5_index(array, sizes))
                elif variant_choice.lower() == 'в':
                    print(positive_elements_above_diagonal(array, sizes))
                elif variant_choice.lower() == 'г':
                    print(swap_first_last_column(array, sizes))
                elif variant_choice.lower() == 'д':
                    print(sum_positive_elements_without_zero(array, sizes))
                else:
                    print('\nНеизвестная команда.\n')
            elif menu_choice == '5':
                program_running = False
            else:
                print('\nНеизвестная команда.\n')
        except UnboundLocalError, TypeError:
            print('Вы не задали размеры массива или не создали его.\n')
    print('\nРабота программы завершена.')


if __name__ == '__main__':
    main()
