from copy import deepcopy
from data_structures import Queue, Stack, LinkedList, HashTable

valid_types = {'ремонт', 'консультация', 'установка'}
valid_priorities = {'обычная', 'срочная'}


def parse_request(line, line_number, used_ids):
    '''разбирает одну строку, возвращает заявки и ошибки'''
    line = line.strip()
    line = line.split(';')

    if len(line) != 5:
        return None, f'Строка {line_number}: неверное количество полей'

    try:
        id = int(line[0])
        name = str(line[1])
        type = str(line[2])
        category = str(line[3])
        priority = str(line[4])

    except ValueError:
        return None, f'Строка {line_number}: неверно указано числовое значение'
    
    if id <= 0:
        return None, f'Строка {line_number}: номер заявки должен быть положительным'

    if not name:
        return None, f'Строка {line_number}: имя клиента не должно быть пустым'

    if type.casefold() not in valid_types:
        return None, f'Строка {line_number}: неизвестный тип заявки'
       
    if not category:
        return None, f'Строка {line_number}: категория заявки не должна быть пустым полем'

        return None, f'Строка {line_number}: '
    if priority.casefold() not in valid_priorities:
        return None, f'Строка {line_number}: неизвестный приоритет'

    if id in used_ids:
        return None, f'Строка {line_number}: повторяющийся номер заявки - {id}'
    return {
        "номер": id,
        "имя": name,
        "тип": type,
        "категория": category.strip(),
        "приоритет": priority.strip()
    }, None

                

def load_requests(file):
    """загружает файл, распределяет заявки по очередям"""
    normal_queue, urgent_queue = Queue(), Queue()
    requests = HashTable()
    used_ids = set()
    errors = []
    valid_count = 0
    categories = set()
    
    try:
        with open(file, 'r', encoding="utf-8") as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()

                if not line:
                    continue

                request, error = parse_request(line, line_number, used_ids)
                if error:
                    errors.append(error)
                    continue
                used_ids.add(request["номер"])
                requests.set(request["номер"], deepcopy(request))
                categories.add(request["категория"])

                if request["приоритет"] == "срочная":
                    urgent_queue.enqueue(request)
                else:
                    normal_queue.enqueue(request)
                valid_count += 1

    except FileNotFoundError:
        errors.append(f"Файл '{file}' не найден")

    if len(requests) == 0:
            errors.append('Не найдено корректных заказов')

    return requests, normal_queue, urgent_queue, errors, valid_count, categories

def serve_request(normal_queue, urgent_queue, history, served_orders, active_stack):
    """обслуживает заявку и добавляет ее в историю"""
    if len(urgent_queue):
        request = urgent_queue.dequeue()
    elif len(normal_queue):
        request = normal_queue.dequeue()
    else:
        return None

    values = []
    while len(active_stack):
        number = active_stack.pop()
        if number != request["номер"]:
            values.append(number)
    for number in reversed(values):
        active_stack.push(number)
    
    history.append(deepcopy(request))
    served_orders.append(request["номер"])
    return request

def cancel_request(id, normal_queue, urgent_queue, active_stack):
    """удаляет заявку из очереди и стека принятых заявок"""
    removed = urgent_queue.remove_value(id)
    if not removed:
        removed = normal_queue.remove_value(id)

    if removed:
        values = []
        while len(active_stack):
            value = active_stack.pop()
            if value != id:
                values.append(value)
        for value in reversed(values):
            active_stack.push(value)
    return removed

def cancel_last_request(active_stack, normal_queue, urgent_queue):
    """отменяет последнюю заявку"""
    if not len(active_stack):
        return None
    id = active_stack.pop()
    if not (urgent_queue.remove_value(id) or normal_queue.remove_value(id)):
        return None
    return id

def request_statistics(requests, served_orders):
    """вычисляет ститистику по типам"""
    last_served = served_orders[-1] if served_orders else None
    stats = {}
    for request_type in sorted(valid_types):
        items = [r for r in requests if r["тип"] == request_type]
        waits = [max(0, last_served - r["номер"]) for r in items if last_served is not None]

        stats[request_type] = {
            "количество": len(items),
            "срочных": sum(r["приоритет"] == "срочная" for r in items),
            "среднее ожидание": (round(sum(waits)/len(waits), 2) if waits else None),
            "максимальное ожидание": max(waits) if waits else None
        }
    return stats

def print_queue(queue):
    """печатает очередь"""
    if not len(queue):
        print('очередь пустая')
    for request in queue.to_list():
        print(f'{request['номер']} | {request['имя']} | {request['тип']} | {request['категория']} | {request['приоритет']}')

def save_report(requests, valid_count, errors, categories, stats, history):
    """сохраняет отчет в файл"""
    with open ('report.txt', "w", encoding="utf-8") as f:
        if requests:
            f.write(f'\n        ОТЧЁТ\n')
            f.write(f'\nКоличество корректных записей: {valid_count}')
            f.write(f'\nКоличество некорректных записей: {len(errors)}')
            f.write(f'\nУникальные категории: {', '.join(categories)}')
            
            f.write('\n\n       СТАТИСТИКА ПО ТИПАМ ЗАЯВОК\n')
            for type, values in stats.items():
                f.write(f'\n    {type}')
                f.write(f'\nКоличество заявок: {values["количество"]}')
                f.write(f'\nКоличество срочных заявок: {values['срочных']}')
                f.write(f'\nСреднее ожидание: {values['среднее ожидание']}')
                f.write(f'\nМаксимальное ожидание: {values['максимальное ожидание']}')

            f.write('\n\n       ОБСЛУЖЕННЫЕ ЗАЯВКИ\n')
            for request in history:
                f.write(f'\n{request['номер']:<5} | {request['имя']:<17} | {request['тип']:<15} | {request['категория']:<15} | {request['приоритет']:<10}')

            f.write('\n\n       ОШИБКИ ВХОДНЫХ ДАННЫХ\n\n')
            if errors:
                f.write('\n'.join(errors))
            else:
                f.write('Ошибок не найдено')

def run_asserts():
    """автоматические проверки"""
    q = Queue()
    q.enqueue({'номер': 1})
    assert q.dequeue()['номер'] == 1
    try:
        q.dequeue()
        assert False, 'пустая очередь должна вызывать ошибку'
    except IndexError:
        pass

    stack = Stack()
    stack.push(10)
    assert stack.pop() == 10
    try:
        stack.pop()
        assert False, 'пустой стек должен вызывать ошибку'
    except IndexError:
        pass

    normal, urgent = Queue(), Queue()
    normal.enqueue({"номер": 1, "приоритет": "обычная"})
    urgent.enqueue({"номер": 2, "приоритет": "срочная"})
    history = LinkedList()
    assert serve_request(normal, urgent, history, [], [])["номер"] == 2
    assert serve_request(normal, urgent, history, [], [])["номер"] == 1
    
def main_programm():
    run_asserts()
    requests, normal_queue, urgent_queue, errors, valid_count, categories = load_requests('input.txt')
    all_requests = [deepcopy(r) for r in requests.values()]
    history = LinkedList()
    active_stack = Stack()
    served_orders = []

    for request in urgent_queue.to_list() + normal_queue.to_list():
        active_stack.push(request['номер'])

    while True:
            print("""
    \n         \033[33mМЕНЮ\033[0m\n
    \033[35m1. Показать заявки в очередях
    2. Обслужить заявку
    3. Отменить заявку по номеру
    4. Отменить последнюю принятую заявку
    5. Показать историю обслуживания
    6. Развернуть историю
    7. Показать статистику
    8. Найти заявку по номеру
    9. Сохранить отчёт
    0. Завершить программу\033[0m\n""")
            choice = input('\033[36mВыберите пункт: \033[0m').strip().casefold()

            if choice == '1':
                print('\n       Срочные заявки')
                print_queue(urgent_queue)
                print('\n       Обычные заявки')
                print_queue(normal_queue)

            elif choice == '2':
                request = serve_request(normal_queue, urgent_queue, history, served_orders, active_stack)
                if request is None:
                    print("Нет заявок для обслуживания.")
                else:
                    print(f'Обслужена заявка: {request['номер']:<5} | {request['имя']:<17} | {request['тип']:<15} | {request['категория']:<15} | {request['приоритет']:<10}')

            elif choice == '3':
                try:
                    id = int(input('\033[36mВведите номер заявки: \033[0m').strip().casefold())
                except ValueError:
                    print('Ошибка: неправильно введен номер')
                    continue
                if cancel_request(id, normal_queue, urgent_queue, active_stack):
                    print(f"Заявка {id} отменена")
                else:
                    print(f"Заявка {id} не найдена в очереди")
                
            elif choice == '4':
                id = cancel_last_request(active_stack, normal_queue, urgent_queue)
                if id is None:
                   print('Очередь заявок пуста')
                else:
                   print(f'Последняя принятая заявка {id} отменена')

            elif choice == '5':
                records = history.to_list()
                if not records:
                    print('История обслуживания пуста')
                else:
                    for request in records:
                        print(f'{request['номер']:<5} | {request['имя']:<17} | {request['тип']:<15} | {request['категория']:<15} | {request['приоритет']:<10}')
               
            elif choice == '6':
                history.reverse()
                print("История развёрнута.")
                for request in history.to_list():
                    print(f'{request['номер']:<5} | {request['имя']:<17} | {request['тип']:<15} | {request['категория']:<15} | {request['приоритет']:<10}')
                    
            elif choice == '7':
                stats = request_statistics(all_requests, served_orders)
                for request_type, values in stats.items():
                    print(f"\n{request_type}\n")
                    print(f"Общее количество заявок: {values['количество']}")
                    print(f"Количество срочных заявок: {values['срочных']}")
                    print(f"Среднее ожидание: {values['среднее ожидание']}")
                    print(f"Максимальное ожидание: {values['максимальное ожидание']}")

            elif choice == '8':
                try:
                    id = int(input("\033[36mВведите номер заявки: \033[0m").strip())
                except ValueError:
                    print("Ошибка: неправильно введен номер")
                    continue
                request = requests.get(id)
                if request is None:
                    request = history.find(id)
                if request is None:
                    print("Заявка не найдена")
                else:
                    print(f'\n{request['номер']:<5} | {request['имя']:<17} | {request['тип']:<15} | {request['категория']:<15} | {request['приоритет']:<10}')
                
            elif choice == '9':
                stats = request_statistics(all_requests, served_orders)
                save_report(requests, valid_count, errors, categories, stats, history.to_list())
                print('\033[31mОтчёт сохранён\033[0m\n')

            elif choice == '0':
                print('\n\033[31mПрограмма завершена\033[0m\n')
                break

            else:
                print('Неизвестный пункт меню. Попробуйте еще раз')
            

main_programm()


