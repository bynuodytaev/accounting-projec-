# Вариант 1: импортируем из salary.py
from application.salary import *

# Вариант 2: импортируем из people.py
# from application.db.people import *

if __name__ == '__main__':
    calculate_salary()  # вызываем функцию, которую импортировали
    # get_employees()   # раскомментируй, если выбрал вариант 2