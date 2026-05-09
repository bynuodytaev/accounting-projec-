import datetime
from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    calculate_salary()
    get_employees()
    


today = datetime.date.today()
print(f"Год: {today.year}")
print(f"Месяц: {today.month}")
print(f"День: {today.day}")
