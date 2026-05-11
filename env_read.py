import os
from dotenv import load_dotenv

load_dotenv()

var_name = "MY_SURNAME"
surname_val = os.getenv(var_name)

if surname_val:
    print(f"\033[32m[dotenv]: Змінна {var_name} знайдена!\033[0m Значення: {surname_val}")
else:
    print(f"\033[31m[dotenv]: Помилка! Змінну {var_name} не знайдено у файлі .env\033[0m")