import random
HELP = """
help - напечатать справку по программе.
add - добавить задачу в список (название задачи запрашиваем у пользователя).
show - напечатать все добавленные задачи.
exit - выход из программы
random - добавление случайной задачи на сегодня"""

run = True
tasks = {}
random_tasks = ['Записаться на курс в Нетологию', 'Создать резюме',
                'Помыть машину', 'Позвонить сестре'
                ]

def add_todo(date, task):
    if date in tasks:
        tasks[date].append(task)
    else:
        tasks[date] = [task]
    print(f'Задача {task} добавлена на {date}.')

while run:
    command = input("Введите команду: ")
    if command == "help":
        print(HELP)

    elif command == "add":
        date = input("Введите дату задачи: ")
        task = input("Введите задачу: ")
        add_todo(date, task)
       
    elif command == 'random':
        task = random.choice(random_tasks)
        add_todo('Сегодня', task)
                
    elif command == "show":
        date = input('Введите дату для отображения задач: ')
        if date in tasks:
            for task in tasks[date]:
                print(f'- {task}')
        else:
            print('Такой даты нет!!!')

    elif command == "exit":
        print("Введение задач завершено! До свидания!")
        run = False

    else:
        print("Введена недоступная команда!")
        break
