from pathlib import Path  #подключаем работу с путями к файлам


def show_stats(lines):  #принимаем строки из примера или файла
    ip_counts = {}  #считаем запросы по ip
    status_counts = {}  #считаем запросы по статусам
    path_counts = {}  #считаем запросы по путям
    total_requests = 0  #считаем все обработанные запросы
    total_bytes = 0  #складываем размеры ответов

    for line in lines:  #берём по одной строке
        sections = line.split('"', 2)  #делим строку по первым двум кавычкам
        if len(sections) != 3:  #проверяем что есть три части
            continue  #пропускаем пустую или неполную строку

        before, request, after = sections  #разбираем три части
        start = before.split(maxsplit=1)  #отделяем ip от остального
        request_parts = request.split()  #делим запрос на метод путь и протокол
        end = after.split(maxsplit=2)  #отделяем статус и размер от агента
        if not start or len(request_parts) != 3 or len(end) < 2:
            continue  #пропускаем строку если в ней не хватает данных

        ip = start[0]  #берём ip
        path = request_parts[1]  #берём путь запроса
        status = end[0]  #берём статус ответа
        if not status.isdecimal() or not end[1].isdecimal():
            continue  #пропускаем строку если статус или размер не число
        size = int(end[1])  #переводим размер ответа в число

        ip_counts[ip] = ip_counts.get(ip, 0) + 1  #прибавляем запрос для ip
        status_counts[status] = status_counts.get(status, 0) + 1  #прибавляем запрос для статуса
        path_counts[path] = path_counts.get(path, 0) + 1  #прибавляем запрос для пути
        total_requests += 1  #увеличиваем общий счётчик
        total_bytes += size  #прибавляем размер ответа

    top_ips = sorted(ip_counts.items(), key=lambda pair: pair[1], reverse=True)[:5]  #берём первые пять ip
    statuses = sorted(status_counts.items(), key=lambda pair: pair[1], reverse=True)  #сортируем все статусы
    top_paths = sorted(path_counts.items(), key=lambda pair: pair[1], reverse=True)[:3]  #берём первые три пути

    print("Топ-5 IP-адресов:")
    for ip, count in top_ips:  #перебираем популярные ip
        percent = count / total_requests * 100  #считаем долю запросов этого ip
        print(f"{ip} — {count} ({percent:.1f}%)")  #выводим количество и процент

    print("Статус-коды:")
    for status, count in statuses:  #перебираем статусы
        percent = count / total_requests * 100  #считаем долю запросов с этим статусом
        print(f"{status} — {count} ({percent:.1f}%)")  #выводим количество и процент

    print("Самые популярные пути:")
    for path, count in top_paths:  #перебираем популярные пути
        print(f"{path} — {count}")  #выводим путь и количество запросов

    print(f"Общий размер ответа: {total_bytes} байт")  #выводим сумму размеров


log_path = Path(__file__).with_name("logs.txt")  #ищем файл рядом со скриптом
with log_path.open(encoding="utf-8") as file:  #открываем файл с логами
    show_stats(file)  #считаем статистику по файлу
