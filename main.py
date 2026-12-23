import life_zone    # Импорт модулей с задачами
import pyramid

def main():
    choice = input('Что запустить? (1 - зона, 2 - пирамида): ') # Выбор порядка запуска
    
    if choice == '1':    # Вариант 1: сначала зона
        life_zone.main()
        pyramid.main()
    elif choice == '2':  # Вариант 2: сначала пирамида
        pyramid.main()
        life_zone.main()
    else:
        print('Ошибка: нужно ввести 1 или 2')

main()    # Запуск программы