import csv
import json

data = [
    ["Имя", "Возраст", "Город", "Должность"],
    ["Анна", 28, "Москва", "Разработчик"],
    ["Борис", 35, "Санкт-Петербург", "Менеджер"],
    ["Вера", 30, "Москва", "Дизайнер"],
    ["Глеб", 40, "Новосибирск", "Разработчик"],
    ["Дарья", 26, "Казань", "Дизайнер"],
    ["Евгений", 33, "Москва", "Менеджер"],
    ["Зоя", 29, "Санкт-Петербург", "Разработчик"],
    ["Игорь", 45, "Новосибирск", "Менеджер"],
    ["Людмила", 31, "Казань", "Разработчик"]
]

with open('csv_file.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(data)

# 2

salary_map = {
    "Разработчик": 120000,
    "Менеджер": 100000,
    "Дизайнер": 90000
}

try:
    with open('csv_file.csv', mode='r', encoding='utf-8') as infile, \
         open('employees_with_salary.csv', mode='w', encoding='utf-8', newline='') as outfile:

        reader = csv.DictReader(infile)
        expected_headers = {'Имя', 'Возраст', 'Город', 'Должность'}
        if not reader.fieldnames or expected_headers - set(reader.fieldnames):
            raise ValueError("Файл csv_file.csv должен содержать заголовки: Имя, Возраст, Город, Должность")

        fieldnames = reader.fieldnames + ['Зарплата']
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            position = row['Должность']
            if position not in salary_map:
                raise ValueError(f"Неизвестная должность: {position}")
            row['Зарплата'] = salary_map[position]
            writer.writerow(row)

    print("Файл employees_with_salary.csv создан.")

except FileNotFoundError:
    print("Ошибка: файл csv_file.csv не найден.")
    exit(1)
except Exception as e:
    print(f"Ошибка при обработке файла: {e}")
    exit(1)

# 4

ages_by_city = {}       
salary_by_position = {} 
count_by_city = {}       
try:
    with open('employees_with_salary.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        required_fields = {'Имя', 'Возраст', 'Город', 'Должность', 'Зарплата'}
        if not reader.fieldnames or required_fields - set(reader.fieldnames):
            raise ValueError("Файл employees_with_salary.csv имеет неверные заголовки")

        for row in reader:
            city = row['Город']
            position = row['Должность']
            age = int(row['Возраст'])
            salary = int(row['Зарплата'])

            if city in ages_by_city:
                ages_by_city[city].append(age)
            else:
                ages_by_city[city] = [age]

            if position in salary_by_position:
                salary_by_position[position] += salary
            else:
                salary_by_position[position] = salary

            if city in count_by_city:
                count_by_city[city] += 1
            else:
                count_by_city[city] = 1

    avg_age_by_city = {}
    for city, ages in ages_by_city.items():
        avg = sum(ages) / len(ages)
        avg_age_by_city[city] = round(avg)

    stats = {
        "средний_возраст_по_городам": avg_age_by_city,
        "сумма_зарплат_по_должностям": salary_by_position,
        "количество_по_городам": count_by_city
    }

    with open('stats.json', mode='w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

    print("Файл stats.json создан.")

except FileNotFoundError:
    print("Ошибка: файл employees_with_salary.csv не найден.")
    exit(1)
except ValueError as e:
    print(f"Ошибка данных: {e}")
    exit(1)
except Exception as e:
    print(f"Ошибка при сборе статистики: {e}")
    exit(1)

print("Все задачи выполнены")