import csv


def load_data():
    with open("data/source.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return data


if __name__ == "__main__":
    data = load_data()

    print("Количество записей:", len(data))
    print("Первая запись:", data[0])

    print("\nКоличество записей по типам:")
    for tournament_type in set(row["type"] for row in data):
        count = sum(1 for row in data if row["type"] == tournament_type)
        print(tournament_type, ":", count)

    print("\nКоличество пустых значений:")
    for column in data[0]:
        count = sum(1 for row in data if not row[column].strip())
        print(column, ":", count)