from load_data import load_data
from collections import Counter
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

data = load_data()

project_dir = Path(__file__).resolve().parent.parent
results_dir = project_dir / "results"
charts_dir = project_dir / "charts"

results_dir.mkdir(exist_ok=True)
charts_dir.mkdir(exist_ok=True)

results = []


def show(text=""):
    print(text)
    results.append(str(text))


years = [int(row["year"]) for row in data]
matches = np.array([int(row["matches"]) for row in data])
teams = np.array([int(row["teams"]) for row in data])

show("ОБЩАЯ СТАТИСТИКА")
show("Количество записей: " + str(len(data)))
show("Первый год: " + str(min(years)))
show("Последний год: " + str(max(years)))
show("Всего матчей: " + str(np.sum(matches)))
show("Среднее количество матчей: " + str(round(np.mean(matches), 2)))
show("Среднее количество участников: " + str(round(np.mean(teams), 2)))

show("\nПОБЕДИТЕЛИ")

winners = Counter(row["winner"] for row in data)

for winner, count in winners.most_common(10):
    show(winner + " - " + str(count))

show("\nПОБЕДИТЕЛИ КЛУБНЫХ ТУРНИРОВ")

club_winners = Counter(
    row["winner"] for row in data
    if row["type"] == "Клубный"
)

for winner, count in club_winners.most_common(10):
    show(winner + " - " + str(count))

show("\nПОБЕДИТЕЛИ ТУРНИРОВ СБОРНЫХ")

national_winners = Counter(
    row["winner"] for row in data
    if row["type"] == "Сборные"
)

for winner, count in national_winners.most_common(10):
    show(winner + " - " + str(count))

show("\nСТАТИСТИКА NUMPY")

show("Минимум матчей: " + str(np.min(matches)))
show("Максимум матчей: " + str(np.max(matches)))
show("Медиана матчей: " + str(np.median(matches)))
show("Минимум участников: " + str(np.min(teams)))
show("Максимум участников: " + str(np.max(teams)))
show("Медиана участников: " + str(np.median(teams)))

show("\nСТАТИСТИКА ПО ТУРНИРАМ")

tournaments = Counter(row["tournament"] for row in data)

for tournament, count in tournaments.items():
    show(tournament + " - " + str(count))

average_matches = {}
average_teams = {}

for tournament in tournaments:
    tournament_data = [
        row for row in data
        if row["tournament"] == tournament
    ]

    tournament_matches = [
        int(row["matches"]) for row in tournament_data
    ]

    tournament_teams = [
        int(row["teams"]) for row in tournament_data
    ]

    average_matches[tournament] = round(np.mean(tournament_matches), 2)
    average_teams[tournament] = round(np.mean(tournament_teams), 2)

show("\nСРЕДНЕЕ КОЛИЧЕСТВО МАТЧЕЙ")

for tournament, average in average_matches.items():
    show(tournament + " - " + str(average))

with open(results_dir / "answers.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(results))


def create_chart(title, labels, values, filename, xlabel):
    fig, ax = plt.subplots(figsize=(11, 6))

    ax.barh(labels[::-1], values[::-1])
    ax.set_title(title)
    ax.set_xlabel(xlabel)

    fig.tight_layout()
    fig.savefig(charts_dir / filename, dpi=150)
    plt.close(fig)


top_clubs = club_winners.most_common(10)
create_chart(
    "Топ-10 клубов по количеству побед",
    [item[0] for item in top_clubs],
    [item[1] for item in top_clubs],
    "club_winners.png",
    "Количество побед"
)

top_national = national_winners.most_common(10)
create_chart(
    "Топ-10 сборных по количеству побед",
    [item[0] for item in top_national],
    [item[1] for item in top_national],
    "national_winners.png",
    "Количество побед"
)

create_chart(
    "Количество розыгрышей по турнирам",
    list(tournaments.keys()),
    list(tournaments.values()),
    "tournaments.png",
    "Количество записей"
)

create_chart(
    "Среднее количество матчей по турнирам",
    list(average_matches.keys()),
    list(average_matches.values()),
    "average_matches.png",
    "Количество матчей"
)

print("\nРезультаты сохранены в папке results")
print("Графики сохранены в папке charts")