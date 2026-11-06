import numpy
import random


def set_array_sizes():
    try:
        lines = int(input('Введите количество строк: '))
        columns = int(input('Введите количество столбцов: '))
        return lines, columns
    except ValueError:
        print('Количество должно быть целым числом.')


def create_array(array_sizes):
    array = numpy.zeros(array_sizes)
    variant_choice = input(
        'Как вы хотите создать массив?\n'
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
                    return None
                array[line_index][column_index] = number
            except ValueError:
                print('Число должно быть целым.')
    return array


def display_negative_element_index(array, array_sizes):
    elements_index = []
    for line_index in range(array_sizes[0]):
        for column_index in range(array_sizes[1]):
            if array[line_index][column_index] < 0:
                element_index = [line_index, column_index]
                elements_index.append(element_index)
    return elements_index


def multiples_of_5_index(array, array_sizes):
    elements_index = []
    elements = []
    for line_index in range(array_sizes[0]):
        for column_index in range(array_sizes[1]):
            if array[line_index][column_index] % 5 == 0:
                element_index = [line_index, column_index]
                elements_index.append(element_index)
                elements.append(int(array[line_index][column_index]))
    return dict(zip(elements, elements_index))


def positive_elements_above_diagonal(array, array_sizes):
    count = 0
    for line_index in range(array_sizes[0]):
        for column_index in range(array_sizes[1]):
            if (
                line_index < column_index
                and array[line_index][column_index] > 0
            ):
                count += 1
    return count


def swap_first_last_column(array, array_sizes):
    for line_index in range(array_sizes[0]):
        array[line_index][0], array[line_index][-1] = (
            array[line_index][-1], array[line_index][0]
        )
    return array


def sum_positive_elements_without_zero(array, array_sizes):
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
    return elements_sum


def main():
    program_running = True
    while program_running:
        menu_choice = input(
            'Что вы хотите сделать?\n'
            '1 - задать размеры массива;\n'
            '2 - создать массив;\n'
            '3 - просмотреть созданный массив;\n'
            '4 - выполнить функцию;\n'
            '5 - выйти из программы;\n'
        )
        try:
            if menu_choice == '1':
                sizes = set_array_sizes()
            elif menu_choice == '2':
                array = create_array(sizes)
            elif menu_choice == '3':
                print(array)
            elif menu_choice == '4':
                variant_choice = input(
                    'Какую функцию вы хотите выполнить?\n'
                    'a) напечатать индексы отрицательных элементов массива;\n'
                    'б) вывести на экран элементы массива, кратные 5,'
                    'и их индексы;\n'
                    'в) найти количество положительный элементов массива,'
                    'расположенных выше главной диагонали;\n'
                    'г) поменять местами первый и последний столбец;\n'
                    'д) вычислить сумму положительных элементов массива,'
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
            elif menu_choice == '5':
                program_running = False
        except UnboundLocalError, TypeError:
            print('Вы не задали размеры массива или не создали его.')


if __name__ == '__main__':
    main()
