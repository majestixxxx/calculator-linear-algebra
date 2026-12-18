# БЛОК 1 ОБЩИЕ ФУНКЦИИ ДЛЯ РАБОТЫ ПРОГРАММЫ

# Функция принимающая первое число (пользователь выбирает что ему нужно) + проверка ввел ли число из допустимого диапозона

def read_integer(message):
    while True:
        try:
            number = int(input(message))

            if number <= 0:
                print("Число должно быть положительным")
                continue

            return number

        except ValueError:
            print("Ошибка: Введите целое число")

# Функция проверяет ввел пользователь число или не число

def read_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Ошибка: Введите число.")

# Функция ввода матрицы

def input_matrix(rows, columns):
    matrix=[]

    for i in range(rows):
        while True:
            print("Введите", columns, "элемента строки", i+1, ":")
            numbers = input().split()

            if len(numbers) != columns:
                print("Ошибка: Неверное количество элементов")
                continue

            try:
                row = []

                for number in numbers:
                    row.append(float(number))

                matrix.append(row)
                break

            except ValueError:
                print("Ошибка: Введите числа")
    return matrix

# Функция красивого вывода числа (округление, без -0.0 и лишних .0)

def format_number(number):
    value = round(number, 3)

    if abs(value) < 1e-10:
        value = 0

    if value == int(value):
        return str(int(value))

    return str(value)

# Фукнция вывода матрицы

def print_matrix(matrix):
    for row in matrix:
        for element in row:
            print(format_number(element), end=" ")
        print()

# Функция вывода расширенной матрицы системы (последний столбец отделён чертой)

def print_augmented_matrix(matrix, columns):
    for row in matrix:
        for j in range(columns):
            print(format_number(row[j]), end=" ")
        print("|", format_number(row[columns]))

# Функция вывода действия над строкой: строка a = строка a - factor * строка b

def print_row_operation(target, factor, source):
    if factor >= 0:
        print("Строка", target + 1, "= строка", target + 1, "-", format_number(factor), "* строка", source + 1)
    else:
        print("Строка", target + 1, "= строка", target + 1, "+", format_number(-factor), "* строка", source + 1)

# Функция составляет строку вида "2*x1 - 67*x2 + 5"

def format_expression(constant, coefficients, free_columns):
    terms = []

    for k in range(len(free_columns)):
        coefficient = coefficients[k]

        if abs(coefficient) < 1e-10:
            continue

        name = "x" + str(free_columns[k] + 1)

        if abs(abs(coefficient) - 1) < 1e-10:
            text = name
        else:
            text = format_number(abs(coefficient)) + "*" + name

        terms.append([coefficient, text])

    if abs(constant) >= 1e-10:
        terms.append([constant, format_number(abs(constant))])

    result = ""

    for coefficient, text in terms:
        if result == "":
            if coefficient < 0:
                result = "-" + text
            else:
                result = text
        else:
            if coefficient < 0:
                result += " - " + text
            else:
                result += " + " + text

    if result == "":
        return "0"

    return result

# Функция вывода решения системы

def print_solution(vector):
    for i in range(len(vector)):
        print("x" + str(i + 1), "=", format_number(vector[i]))

#Функция ввода вектора

def input_vector(size):
    while True:
        print("Введите", size, "элементов вектора:")
        numbers = input().split()

        if len(numbers) != size:
            print("Ошибка: Неверное количество элементов")
            continue

        try:
            vector = []

            for number in numbers:
                vector.append(float(number))

            return vector

        except ValueError:
            print("Ошибка: Введите числа")

# Функция вывода вектора

def print_vector(vector):
    for element in vector:
        print(format_number(element), end=" ")
    print()

#БЛОК 2 ОПЕРАЦИИ С МАТРИЦАМИ

# Сложение матриц

def add_matrices(matrix_a, matrix_b):
    rows = len(matrix_a)
    columns = len(matrix_a[0])

    result = []

    for i in range(rows):
        row=[]

        for j in range(columns):
            row.append(matrix_a[i][j] + matrix_b[i][j])

        result.append(row)

    return result

# Вычитание матриц

def subtract_matrices(matrix_a, matrix_b):
    rows = len(matrix_a)
    columns = len(matrix_a[0])

    result = []

    for i in range(rows):
        row=[]

        for j in range(columns):
            row.append(matrix_a[i][j] - matrix_b[i][j])

        result.append(row)

    return result

# Умножение матрицы на число

def multiply_matrix_by_number(matrix,number):
    result = []

    for row in matrix:
        new_row = []

        for element in row:
            new_row.append(element * number)

        result.append(new_row)

    return result

# Умножение матриц

def multiply_matrices(matrix_a, matrix_b):
    rows_a = len(matrix_a)
    columns_a = len(matrix_a[0])
    columns_b = len(matrix_b[0])

    result =[]

    for i in range(rows_a):
        row =[]

        for j in range(columns_b):
            total = 0

            for k in range(columns_a):
                total += matrix_a[i][k] * matrix_b[k][j]

            row.append(total)

        result.append(row)

    return result

# Траспонирование матрицы

def transpose_matrix(matrix):
    rows = len(matrix)
    columns = len(matrix[0])

    result = []

    for j in range(columns):
        row=[]

        for i in range(rows):
            row.append(matrix[i][j])

        result.append(row)

    return result

# Определитель матрицы приведением к треугольному виду сверху

def calculate_determinant(matrix):
    size = len(matrix)
    temp = [row[:] for row in matrix]
    determinant = 1

    for i in range(size):
        pivot = i

        for j in range(i+1, size):
            if abs(temp[j][i]) > abs(temp[pivot][i]):
                pivot = j

        if abs(temp[pivot][i]) < 1e-10:
            return 0

        if pivot != i:
            temp[i], temp[pivot] = temp[pivot], temp[i]
            determinant *= -1

        pivot_value = temp[i][i]
        determinant *= pivot_value

        for j in range(i+1, size):
            factor = temp[j][i] / pivot_value

            for k in range(i + 1, size):
                temp[j][k] -= factor * temp[i][k]

    return determinant

# Ранг матрицы методом гаусса

def calculate_rank(matrix):
    rows = len(matrix)
    columns = len(matrix[0])

    temp = [row[:] for row in matrix]

    rank = 0
    current_row = 0

    for column in range(columns):
        if current_row >= rows:
            break

        pivot = current_row

        for i in range(current_row + 1, rows):
            if abs(temp[i][column]) > abs(temp[pivot][column]):
                pivot = i

        if abs(temp[pivot][column]) < 1e-10:
            continue

        temp[current_row], temp[pivot] = temp[pivot], temp[current_row]

        pivot_value = temp[current_row][column]

        for i in range(current_row + 1, rows):
            factor = temp[i][column] / pivot_value

            for j in range(column, columns):
                temp[i][j] -= factor * temp[current_row][j]

        rank += 1
        current_row += 1

    print("Ступенчатый вид матрицы:")
    print_matrix(temp)

    return rank

# Минор для обратной матрицы

def get_minor(matrix, row, column):
    minor = []

    for i in range(len(matrix)):
        if i != row:
            new_row = []

            for j in range(len(matrix)):
                if j != column:
                    new_row.append(matrix[i][j])

            minor.append(new_row)

    return minor

# Сама обратная матрица через определители

def inverse_matrix(matrix):
    size = len(matrix)
    determinant = calculate_determinant(matrix)

    if abs(determinant) < 1e-10:
        return None

    cofactors = []

    for i in range(size):
        row = []

        for j in range(size):
            minor = get_minor(matrix, i, j)
            minor_determinant = calculate_determinant(minor)

            cofactor = ((-1) ** (i + j)) * minor_determinant
            row.append(cofactor)

        cofactors.append(row)

    cofactors = transpose_matrix(cofactors)

    inverse = []

    for i in range(size):
        row = []

        for j in range(size):
            row.append(cofactors[i][j] / determinant)

        inverse.append(row)

    return inverse

# БЛОК 3 РЕШЕНИЕ СЛАУ

# Матричный метод

def solve_matrix_method(matrix, vector):
    determinant = calculate_determinant(matrix)

    print("\nОпределитель матрицы A:", format_number(determinant))

    inverse = inverse_matrix(matrix)

    if inverse is None:
        return None

    print("\nОбратная матрица A^-1:")
    print_matrix(inverse)

    vector_matrix = []

    for element in vector:
        vector_matrix.append([element])

    print("\nСтолбец свободных членов B:")
    print_matrix(vector_matrix)

    result = multiply_matrices(inverse, vector_matrix)

    print("\nX = A^-1 * B:")
    print_matrix(result)

    answer = []

    for row in result:
        answer.append(row[0])

    return answer

# Метод крамера

def solve_cramer_method(matrix, vector):
    size = len(matrix)

    determinant = calculate_determinant(matrix)

    print("\nОпределитель матрицы A: D =", format_number(determinant))

    if abs(determinant) < 1e-10:
        return None

    result = []

    for i in range(size):
        temp = [row[:] for row in matrix]

        for j in range(size):
            temp[j][i] = vector[j]

        new_determinant = calculate_determinant(temp)

        print("\nМатрица, где столбец", i + 1, "заменён на свободные члены:")
        print_matrix(temp)
        print("D" + str(i + 1), "=", format_number(new_determinant))
        print("x" + str(i + 1), "= D" + str(i + 1), "/ D =", format_number(new_determinant), "/", format_number(determinant), "=", format_number(new_determinant / determinant))

        result.append(new_determinant / determinant)

    return result

# Метод Гаусса

def solve_gauss_method(matrix, vector):
    rows = len(matrix)
    columns = len(matrix[0])

    temp = [matrix[i][:] + [vector[i]] for i in range(rows)]

    print("\nРасширенная матрица системы:")
    print_augmented_matrix(temp, columns)

    current_row = 0
    pivot_columns = []
    step = 1

    # прямой ход (приведение к ступенчатому виду)

    for column in range(columns):
        if current_row >= rows:
            break

        pivot = current_row

        for i in range(current_row + 1, rows):
            if abs(temp[i][column]) > abs(temp[pivot][column]):
                pivot = i

        if abs(temp[pivot][column]) < 1e-10:
            continue

        print("\nШаг", step, "(столбец", str(column + 1) + "):")

        if pivot != current_row:
            print("Меняем местами строки", current_row + 1, "и", pivot + 1)
            temp[current_row], temp[pivot] = temp[pivot], temp[current_row]

        pivot_value = temp[current_row][column]

        for i in range(current_row + 1, rows):
            factor = temp[i][column] / pivot_value

            if abs(factor) < 1e-10:
                continue

            print_row_operation(i, factor, current_row)

            for j in range(column, columns + 1):
                temp[i][j] -= factor * temp[current_row][j]

            temp[i][column] = 0

        print_augmented_matrix(temp, columns)

        pivot_columns.append(column)
        current_row += 1
        step += 1

    for i in range(rows):
        if all(abs(temp[i][j]) < 1e-10 for j in range(columns)):
            if abs(temp[i][columns]) >= 1e-10:
                print("\nСтрока", i + 1, "имеет вид 0 =", format_number(temp[i][columns]), "- противоречие")
                return None

    # бесконечно много решений: базисные и свободные переменные

    if len(pivot_columns) < columns:
        print("\nЧисло ведущих переменных (", len(pivot_columns), ") меньше числа неизвестных (", columns, ")")
        print("Приводим матрицу к улучшенному ступенчатому виду (обратный ход):")

        for i in range(len(pivot_columns) - 1, -1, -1):
            column = pivot_columns[i]
            pivot_value = temp[i][column]

            if abs(pivot_value - 1) > 1e-10:
                print("Строка", i + 1, "= строка", i + 1, "/", format_number(pivot_value))

                for j in range(columns + 1):
                    temp[i][j] /= pivot_value

            for k in range(i):
                factor = temp[k][column]

                if abs(factor) < 1e-10:
                    continue

                print_row_operation(k, factor, i)

                for j in range(columns + 1):
                    temp[k][j] -= factor * temp[i][j]

                temp[k][column] = 0

        print_augmented_matrix(temp, columns)

        free_columns = []

        for j in range(columns):
            if j not in pivot_columns:
                free_columns.append(j)

        basic_names = []
        free_names = []

        for j in pivot_columns:
            basic_names.append("x" + str(j + 1))

        for j in free_columns:
            free_names.append("x" + str(j + 1))

        print("\nБазисные переменные:", ", ".join(basic_names))
        print("Свободные переменные:", ", ".join(free_names), "(могут принимать любые значения)")

        print("\nОбщее решение:")

        for i in range(len(pivot_columns)):
            column = pivot_columns[i]

            coefficients = []

            for j in free_columns:
                coefficients.append(-temp[i][j])

            print("x" + str(column + 1), "=", format_expression(temp[i][columns], coefficients, free_columns))

        for j in free_columns:
            print("x" + str(j + 1), "- любое число")

        return "infinite"

    # единственное решение: обратный ход

    print("\nОбратный ход:")

    result = [0] * columns

    for i in range(len(pivot_columns) - 1, -1, -1):
        column = pivot_columns[i]
        value = temp[i][columns]

        for j in range(column + 1, columns):
            value -= temp[i][j] * result[j]

        result[column] = value / temp[i][column]

        print("x" + str(column + 1), "=", format_number(result[column]))

    return result

# Сложение векторов

def add_vectors(vector_a, vector_b):
    size = len(vector_a)

    result = []

    for i in range(size):
        result.append(vector_a[i] + vector_b[i])

    return result

#Вычитание векторов

def subtract_vectors(vector_a, vector_b):
    size = len(vector_a)

    result = []

    for i in range(size):
        result.append(vector_a[i] - vector_b[i])

    return result

#Умножение вектора на число

def multiply_vector_by_number(vector, number):
    result = []

    for element in vector:
        result.append(element * number)

    return result

# Скалярное произведение

def dot_product(vector_a, vector_b):
    size = len(vector_a)

    result = 0

    for i in range(size):
        result += vector_a[i] * vector_b[i]

    return result

# Векторное произведение

def cross_product(vector_a, vector_b):
    x = vector_a[1] * vector_b[2] - vector_a[2] * vector_b[1]
    y = vector_a[2] * vector_b[0] - vector_a[0] * vector_b[2]
    z = vector_a[0] * vector_b[1] - vector_a[1] * vector_b[0]

    return [x, y, z]

# Смешанное произведение

def mixed_product(vector_a, vector_b, vector_c):
    cross = cross_product(vector_b, vector_c)
    result = dot_product(vector_a, cross)

    return result

# меню вывод

def show_main_menu():
    print("\n===== КАЛЬКУЛЯТОР ЛИНЕЙНОЙ АЛГЕБРЫ =====")
    print("1. Операции с матрицами")
    print("2. Решение СЛАУ")
    print("3. Операции с векторами")
    print("0. Выход")

# выбор раздела

def main():
    while True:
        show_main_menu()

        choice = input("Выберите раздел:").strip()

        if choice == "1":
            matrix_operations()

        elif choice == "2":
            solve_slae()

        elif choice == "3":
            vector_operations()

        elif choice == "0":
            print("Программа завершена")
            break

        else:
            print("Ошибка: Выберите существующий пункт меню")

# векторс выводс

def show_vector_menu():
    print("\n===== ОПЕРАЦИИ С ВЕКТОРАМИ =====")
    print("1. Сложение векторов")
    print("2. Вычитание векторов")
    print("3. Умножение вектора на число")
    print("4. Скалярное произведение")
    print("5. Векторное произведение")
    print("6. Смешанное произведение")
    print("0. Назад")

# векторс фуцнкци

def vector_operations():
    while True:
        show_vector_menu()

        choice = input("Выберите операцию: ")

        if choice == "0":
            break

        elif choice == "1" or choice == "2" or choice == "4":
            size = read_integer("Введите размерность векторов: ")

            vector_a = input_vector(size)
            vector_b = input_vector(size)

            if choice == "1":
                result = add_vectors(vector_a, vector_b)

            elif choice == "2":
                result = subtract_vectors(vector_a, vector_b)

            else:
                result = dot_product(vector_a, vector_b)

            print("Результат:")
            if choice == "4":
                print(result)
            else:
                print_vector(result)

        elif choice == "3":
            size = read_integer("Введите размерность вектора: ")
            vector = input_vector(size)
            number = read_number("Введите число: ")

            result = multiply_vector_by_number(vector, number)

            print("Результат:")
            print_vector(result)

        elif choice == "5":
            print("Введите координаты первого вектора:")
            vector_a = input_vector(3)

            print("Введите координаты второго вектора:")
            vector_b = input_vector(3)

            result = cross_product(vector_a, vector_b)

            print("Результат:")
            print_vector(result)

        elif choice == "6":
            print("Введите координаты первого вектора:")
            vector_a = input_vector(3)

            print("Введите координаты второго вектора:")
            vector_b = input_vector(3)

            print("Введите координаты третьего вектора:")
            vector_c = input_vector(3)

            result = mixed_product(vector_a, vector_b, vector_c)

            print("Результат:")
            print(result)

        else:
            print("Ошибка: выберите существующий пункт меню")

# матрх вывод

def show_matrix_menu():
    print("\n===== ОПЕРАЦИИ С МАТРИЦАМИ =====")
    print("1. Сложение матриц")
    print("2. Вычитание матриц")
    print("3. Умножение матрицы на число")
    print("4. Умножение матриц")
    print("5. Транспонирование матрицы")
    print("6. Вычисление определителя")
    print("7. Вычисление ранга")
    print("0. Назад")

# матрх фнкции

def matrix_operations():
    while True:
        show_matrix_menu()

        choice = input("Выберите операцию: ").strip()

        if choice == "0":
            break

        # слож и выч матрх
        elif choice == "1" or choice == "2":
            rows = read_integer("Введите количество строк: ")
            columns = read_integer("Введите количество столбцов: ")

            print("Введите первую матрицу:")
            matrix_a = input_matrix(rows, columns)

            print("Введите вторую матрицу:")
            matrix_b = input_matrix(rows, columns)

            if choice == "1":
                result = add_matrices(matrix_a, matrix_b)
            else:
                result = subtract_matrices(matrix_a, matrix_b)

            print("Результат:")
            print_matrix(result)

        # умнож4
        elif choice == "3":
            rows = read_integer("Введите количество строк: ")
            columns = read_integer("Введите количество столбцов: ")

            matrix = input_matrix(rows, columns)
            number = read_number("Введите число: ")

            result = multiply_matrix_by_number(matrix, number)

            print("Результат:")
            print_matrix(result)

        # умнож
        elif choice == "4":
            rows_a = read_integer("Введите количество строк первой матрицы: ")
            columns_a = read_integer("Введите количество столбцов первой матрицы: ")

            print("Введите первую матрицу:")
            matrix_a = input_matrix(rows_a, columns_a)

            columns_b = read_integer("Введите количество столбцов второй матрицы: ")

            print("Введите вторую матрицу:")
            matrix_b = input_matrix(columns_a, columns_b)

            result = multiply_matrices(matrix_a, matrix_b)

            print("Результат:")
            print_matrix(result)

        # транспон
        elif choice == "5":
            rows = read_integer("Введите количество строк: ")
            columns = read_integer("Введите количество столбцов: ")

            matrix = input_matrix(rows, columns)

            result = transpose_matrix(matrix)

            print("Результат:")
            print_matrix(result)

        # опред
        elif choice == "6":
            size = read_integer("Введите размерность квадратной матрицы: ")

            matrix = input_matrix(size, size)

            result = calculate_determinant(matrix)

            print("Определитель матрицы:", round(result, 3))

        # рангн
        elif choice == "7":
            rows = read_integer("Введите количество строк: ")
            columns = read_integer("Введите количество столбцов: ")

            matrix = input_matrix(rows, columns)

            result = calculate_rank(matrix)

            print("Ранг матрицы:", result)

        else:
            print("Ошибка: выберите существующий пункт меню")

# слау фцнкции вывод

def show_slae_menu():
    print("\n===== РЕШЕНИЕ СЛАУ =====")
    print("1. Матричный метод")
    print("2. Метод Крамера")
    print("3. Метод Гаусса")
    print("0. Назад")

# слау функции

def solve_slae():
    while True:
        show_slae_menu()

        choice = input("Выберите метод: ").strip()

        if choice == "0":
            break

        elif choice == "1" or choice == "2":
            size = read_integer("Введите количество уравнений и неизвестных: ")

            print("Введите матрицу коэффициентов:")
            matrix = input_matrix(size, size)

            print("Введите свободные члены:")
            vector = input_vector(size)

            if choice == "1":
                result = solve_matrix_method(matrix, vector)

                if result is None:
                    print("Решение матричным методом невозможно: определитель равен нулю")
                else:
                    print("\nРешение системы:")
                    print_solution(result)

            else:
                result = solve_cramer_method(matrix, vector)

                if result is None:
                    print("Метод Крамера неприменим: определитель равен нулю")
                else:
                    print("\nРешение системы:")
                    print_solution(result)

        elif choice == "3":
            rows = read_integer("Введите количество уравнений: ")
            columns = read_integer("Введите количество неизвестных: ")

            print("Введите матрицу коэффициентов:")
            matrix = input_matrix(rows, columns)

            print("Введите свободные члены:")
            vector = input_vector(rows)

            result = solve_gauss_method(matrix, vector)

            if result is None:
                print("Система несовместна: решений нет")

            elif result == "infinite":
                print("Система имеет бесконечно много решений")

            else:
                print("\nРешение системы:")
                print_solution(result)

        else:
            print("Ошибка: выберите существующий пункт меню")

main()