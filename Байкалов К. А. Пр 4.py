def set_array_sizes():
    lines = input('Введите количество строк: ')
    columns = input('Введите количество столбцов: ')
    return lines, columns


def main():
    menu_choice = input(
        'Что вы хотите сделать?\n'
        '1 - задать размеры массива;\n'
    )
    if menu_choice == '1':
        sizes = set_array_sizes()


if __name__ == '__main__':
    main()
