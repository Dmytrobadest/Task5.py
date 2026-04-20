import json


data = {
    "Іваненко": ["Іван", "Іванович", 2000],
    "Петренко": ["Петро", "Петрович", 1999],
    "Сидоренко": ["Олег", "Ігорович", 2001],
    "Коваленко": ["Марія", "Олександрівна", 2002],
    "Мельник": ["Андрій", "Сергійович", 1998],
    "Шевченко": ["Оксана", "Василівна", 2000],
    "Бондар": ["Юлія", "Миколаївна", 2003],
    "Ткаченко": ["Дмитро", "Андрійович", 1997],
    "Кравченко": ["Наталія", "Іванівна", 2001],
    "Романюк": ["Віктор", "Петрович", 1999]
}


with open("students.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("Записано в файл students.json")


with open("students.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)

print("\n=== ЗЧИТАНІ ДАНІ ===")


for surname, info in loaded_data.items():
    name, father, year = info
    print(f"{surname} {name} {father}, {year}")