import random  #для генерации случайных чисел
from statistics import median  #для поиска медианы
from time import perf_counter  #для измерения времени


def make_data():  #создаем наборы данных
    random.seed(42)  #фиксируем последовательность случайных чисел
    base = [random.randint(0, 9999) for _ in range(5000)]  #создаем 5000 чисел
    data = {  #создаем словарь с пятью наборами
        "A_random": base,  #случайные числа
        "B_sorted": sorted(base),  #числа по возрастанию
        "C_reverse": sorted(base, reverse=True),  #числа по убыванию
        "D_nearly": None,  #пока оставляем пустое значение
        "E_dups": [random.randint(0, 49) for _ in range(5000)],  #числа с повторами
    }

    nearly = sorted(base)  #создаем отсортированный список
    for _ in range(50):  #делаем 50 перестановок
        i = random.randint(0, len(nearly) - 2)  #выбираем случайный индекс
        nearly[i], nearly[i + 1] = nearly[i + 1], nearly[i]  #меняем соседей местами
    data["D_nearly"] = nearly  #добавляем готовый набор d
    return data  #возвращаем все наборы


def bubble_sort(a):  #обычная пузырьковая сортировка
    result = a.copy()  #копируем исходный список
    cmp_count = 0  #счетчик сравнений
    swap_count = 0  #счетчик обменов

    for end in range(len(result) - 1, 0, -1):  #уменьшаем границу прохода
        for j in range(end):  #перебираем соседние элементы
            cmp_count += 1  #считаем сравнение
            if result[j] > result[j + 1]:  #проверяем порядок чисел
                result[j], result[j + 1] = result[j + 1], result[j]  #меняем числа местами
                swap_count += 1  #считаем обмен

    return result, cmp_count, swap_count  #возвращаем результат и счетчики


def bubble_early_exit(a):  #сортировка с ранним выходом
    result = a.copy()  #копируем список
    cmp_count = 0  #счетчик сравнений
    swap_count = 0  #счетчик обменов

    for end in range(len(result) - 1, 0, -1):  #уменьшаем границу прохода
        swapped = False  #в начале прохода обменов нет
        for j in range(end):  #перебираем соседние элементы
            cmp_count += 1  #считаем сравнение
            if result[j] > result[j + 1]:  #проверяем порядок чисел
                result[j], result[j + 1] = result[j + 1], result[j]  #меняем числа местами
                swap_count += 1  #считаем обмен
                swapped = True  #запоминаем что был обмен
        if not swapped:  #если за проход обменов не было
            break  #заканчиваем цикл

    return result, cmp_count, swap_count  #возвращаем результат и счетчики


def bubble_last_swap(a):  #сортировка с границей последнего обмена
    result = a.copy()  #копируем список
    cmp_count = 0  #счетчик сравнений
    swap_count = 0  #счетчик обменов
    end = len(result) - 1  #индекс последнего элемента

    while end > 0:  #пока есть что сравнивать
        last_swap = 0  #начальная граница последнего обмена
        for j in range(end):  #перебираем элементы до границы
            cmp_count += 1  #считаем сравнение
            if result[j] > result[j + 1]:  #проверяем порядок чисел
                result[j], result[j + 1] = result[j + 1], result[j]  #меняем числа местами
                swap_count += 1  #считаем обмен
                last_swap = j  #запоминаем индекс последнего обмена
        end = last_swap  #сокращаем следующий проход

    return result, cmp_count, swap_count  #возвращаем результат и счетчики


def measure(sort_function, source, expected):  #замеряем время и проверяем сортировку
    original = source.copy()  #сохраняем исходный список
    times = []  #список для времени запусков

    for _ in range(3):  #запускаем сортировку три раза
        start = perf_counter()  #запоминаем время начала
        result, cmp_count, swap_count = sort_function(source)  #запускаем выбранную сортировку
        times.append(perf_counter() - start)  #сохраняем время работы

        if result != expected:  #проверяем правильность сортировки
            raise AssertionError("Результат сортировки неверен")  #выдаем ошибку
        if source != original:  #проверяем исходный список
            raise AssertionError("Исходный список был изменен")  #выдаем ошибку

    return cmp_count, swap_count, median(times)  #возвращаем счетчики и медиану времени


def main():  #основная функция
    data = make_data()  #создаем наборы
    n = len(data["A_random"])  #узнаем количество элементов
    expected_cmp = n * (n - 1) // 2  #считаем ожидаемое количество сравнений
    versions = [  #список версий сортировки
        ("baseline", bubble_sort),  #обычная сортировка
        ("early_exit", bubble_early_exit),  #ранний выход
        ("last_swap", bubble_last_swap),  #граница последнего обмена
    ]

    print(f"Ожидаемое число сравнений: {expected_cmp}")  #выводим ожидаемый результат
    print(  #выводим заголовки таблицы
        f"{'Набор':<10} {'Версия':<12} {'Сравнения':>12} "
        f"{'Обмены':>12} {'Время, с':>10} {'Проверка':>9}"
    )

    for name, source in data.items():  #перебираем все наборы
        expected = sorted(source)  #получаем правильный ответ для проверки
        for label, sort_function in versions:  #перебираем все версии сортировки
            cmp_count, swap_count, seconds = measure(  #получаем результаты измерений
                sort_function, source, expected
            )
            if label == "baseline" and cmp_count != expected_cmp:  #проверяем число сравнений базовой версии
                raise AssertionError("Неверное число сравнений")  #выдаем ошибку если не совпало

            print(  #выводим строку с результатами
                f"{name:<10} {label:<12} {cmp_count:>12} "
                f"{swap_count:>12} {seconds:>10.6f} {'OK':>9}"
            )


if __name__ == "__main__":
    main()
