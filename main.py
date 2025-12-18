import json

# 2

country_data = {
    "Название" : "Великобритания",
    "Столица" : "Лондон",
    "Население" : 70000000
}

with open('country.json', 'w', encoding='utf-8') as file:
    json.dump(country_data, file, ensure_ascii=False, indent=4)

# 4

with open('country.json', 'r', encoding='utf-8') as file:
    country_data = json.load(file)

country_data["Язык"] = "Английский"

with open('country.json', 'w', encoding='utf-8') as file:
    json.dump(country_data, file, ensure_ascii=False, indent=4)

