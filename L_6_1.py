import xml.etree.ElementTree as ET
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt


# ==========================================
# ЗАДАЧА 1: Загрузка данных и общая статистика
# ==========================================


def load_users_data(filename="users.xml"):
    """Загружает данные о пользователях из XML-файла."""
    try:
        users_tree = ET.parse(filename)
        users = []
        for user_elem in users_tree.getroot().findall("user"):
            user = {
                "user_id": int(user_elem.find("user_id").text),
                "name": user_elem.find("name").text.strip(),
                "age": int(user_elem.find("age").text),
                "weight": int(user_elem.find("weight").text),
                "fitness_level": user_elem.find("fitness_level")
                .text.strip()
                .lower(),
                "workouts": [],
            }
            users.append(user)
        return users
    except FileNotFoundError:
        print(f"Файл {filename} не найден")
        return []


def load_workouts_data(filename="workouts.xml"):
    """Загружает данные о тренировках из XML-файла."""
    try:
        workouts_tree = ET.parse(filename)
        workouts = []
        for w_elem in workouts_tree.getroot().findall("workout"):
            workout = {
                "workout_id": int(w_elem.find("workout_id").text),
                "user_id": int(w_elem.find("user_id").text),
                "date": w_elem.find("date").text.strip(),
                "type": w_elem.find("type").text.strip().lower(),
                "duration": int(w_elem.find("duration").text),
                "distance": float(w_elem.find("distance").text),
                "calories": int(w_elem.find("calories").text),
                "avg_heart_rate": int(w_elem.find("avg_heart_rate").text),
                "intensity": w_elem.find("intensity").text.strip().lower(),
            }
            workouts.append(workout)
        return workouts
    except FileNotFoundError:
        print(f"Файл {filename} не найден")
        return []


def attach_workouts_to_users(users, workouts):
    """Привязывает тренировки к соответствующим пользователям по user_id."""
    user_map = {u["user_id"]: u for u in users}
    for w in workouts:
        if w["user_id"] in user_map:
            user_map[w["user_id"]]["workouts"].append(w)


def get_stats(users, workouts):
    """Рассчитывает и выводит общую статистику."""
    total_workouts = len(workouts)
    total_users = len(users)
    total_calories = sum(w["calories"] for w in workouts)
    total_hours = sum(w["duration"] for w in workouts) / 60.0
    total_distance = sum(w["distance"] for w in workouts)

    print("ОБЩАЯ СТАТИСТИКА")
    print("===========================")
    print(f"Всего тренировок: {total_workouts}")
    print(f"Всего пользователей: {total_users}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км\n")


# ==========================================
# ЗАДАЧА 2: Анализ активности и типов тренировок
# ==========================================


def analyze_user_activity(users):
    """Считает показатели пользователей и выводит ТОП-3 активных."""
    stats = []
    for u in users:
        u_workouts = u.get("workouts", [])
        count = len(u_workouts)
        calories = sum(w["calories"] for w in u_workouts)
        hours = sum(w["duration"] for w in u_workouts) / 60.0
        stats.append({
            "name": u["name"],
            "fitness_level": u["fitness_level"],
            "count": count,
            "calories": calories,
            "hours": hours,
        })

    stats.sort(key=lambda x: (x["count"], x["calories"]), reverse=True)

    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    for i, s in enumerate(stats[:3], start=1):
        print(f"  {i}. {s['name']} ({s['fitness_level']}):")
        print(f"   Тренировок: {s['count']}")
        print(f"   Калорий: {s['calories']}")
        print(f"   Время: {s['hours']:.1f} часов\n")


def analyze_workout_types(workouts):
    """Выводит распределение тренировок по их типам."""
    total = len(workouts)
    if total == 0:
        return

    grouped = {}
    for w in workouts:
        grouped.setdefault(w["type"], []).append(w)

    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for w_type, w_list in grouped.items():
        count = len(w_list)
        percent = (count / total) * 100
        avg_dur = round(sum(w["duration"] for w in w_list) / count)
        avg_cal = round(sum(w["calories"] for w in w_list) / count)

        print(
            f"  {w_type.capitalize()}: {count} тренировок ({percent:.1f}%)"
        )
        print(f"    Средняя длительность: {avg_dur} мин")
        print(f"    Средние калории: {avg_cal} ккал")
    print()


def find_user_workouts(users, user_name):
    """Находит пользователя по имени и возвращает его тренировки."""
    user = next(
        (u for u in users if u["name"].lower() == user_name.lower()), None
    )
    return user["workouts"] if user else []


def analyze_user(user, u_workouts):
    """Выводит детальный анализ тренировок выбранного пользователя."""
    if not user:
        print("Пользователь не найден.\n")
        return

    total_workouts = len(u_workouts)
    total_calories = sum(w["calories"] for w in u_workouts)
    total_time_hours = sum(w["duration"] for w in u_workouts) / 60.0
    total_distance = sum(w["distance"] for w in u_workouts)
    avg_calories = total_calories / total_workouts if total_workouts > 0 else 0

    if total_workouts > 0:
        type_counts = {}
        for w in u_workouts:
            type_counts[w["type"]] = type_counts.get(w["type"], 0) + 1
        fav_type = max(type_counts, key=type_counts.get)
    else:
        fav_type = "нет данных"

    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("===========================================")
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {total_workouts}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_time_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км")
    print(f"Средние калории за тренировку: {avg_calories:.0f}")
    print(f"Любимый тип тренировки: {fav_type}\n")


# ==========================================
# ЗАДАЧА 3: Визуализация данных (matplotlib)
# ==========================================


def visualize_data(users, workouts):
    """Строит 4 диаграммы на одном полотне (2x2)."""
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 7.5))
    fig.suptitle(
        "Аналитика данных фитнес-трекера", fontsize=15, fontweight="bold"
    )

    # 1. Круговая диаграмма: распределение типов тренировок
    type_counts = {}
    for w in workouts:
        t = w["type"]
        type_counts[t] = type_counts.get(t, 0) + 1

    axes[0, 0].pie(
        type_counts.values(),
        labels=type_counts.keys(),
        autopct="%1.1f%%",
        startangle=90,
        colors=["#2b7bba", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"],
    )
    axes[0, 0].set_title(
        "Распределение типов тренировок", fontweight="bold"
    )

    # 2. Столбчатая диаграмма: активность пользователей
    sorted_act = sorted(
        users, key=lambda u: len(u.get("workouts", [])), reverse=True
    )
    act_names = [u["name"] for u in sorted_act]
    act_counts = [len(u.get("workouts", [])) for u in sorted_act]

    bars_act = axes[0, 1].bar(act_names, act_counts, color="#87ceeb")
    axes[0, 1].set_title(
        "Активность пользователей (количество тренировок)", fontweight="bold"
    )
    axes[0, 1].set_xlabel("Пользователи")
    axes[0, 1].set_ylabel("Количество тренировок")
    axes[0, 1].tick_params(axis="x", rotation=35)
    axes[0, 1].set_ylim(0, max(act_counts) + 1.5 if act_counts else 10)
    axes[0, 1].bar_label(bars_act, padding=2, fontsize=9)

    # 3. Столбчатая диаграмма: эффективность тренировок (калории/минуту)
    type_stats = {}
    for w in workouts:
        t = w["type"]
        type_stats.setdefault(t, {"cal": 0, "dur": 0})
        type_stats[t]["cal"] += w["calories"]
        type_stats[t]["dur"] += w["duration"]

    eff_list = [
        (t, d["cal"] / d["dur"] if d["dur"] > 0 else 0)
        for t, d in type_stats.items()
    ]
    eff_list.sort(key=lambda x: x[1], reverse=True)

    eff_types = [x[0] for x in eff_list]
    eff_vals = [x[1] for x in eff_list]

    bars_eff = axes[1, 0].bar(eff_types, eff_vals, color="#9932cc")
    axes[1, 0].set_title(
        "Эффективность тренировок (калории/минуту)", fontweight="bold"
    )
    axes[1, 0].set_xlabel("Тип тренировки")
    axes[1, 0].set_ylabel("Калории в минуту")
    axes[1, 0].tick_params(axis="x", rotation=35)
    axes[1, 0].set_ylim(0, max(eff_vals) + 1.2 if eff_vals else 10)
    axes[1, 0].bar_label(bars_eff, fmt="%.2f", padding=2, fontsize=9)

    # 4. Сравнительная диаграмма пользователей (калории + цвет по уровню)
    comp_list = [
        (
            u["name"],
            sum(w["calories"] for w in u.get("workouts", [])),
            u["fitness_level"],
        )
        for u in users
    ]
    comp_list.sort(key=lambda x: x[1], reverse=True)

    comp_names = [x[0] for x in comp_list]
    comp_cals = [x[1] for x in comp_list]
    color_map = {
        "продвинутый": "#ff4d4d",
        "средний": "#ffb84d",
        "начальный": "#5cd65c",
    }
    comp_colors = [color_map.get(x[2], "#87ceeb") for x in comp_list]

    bars_comp = axes[1, 1].bar(comp_names, comp_cals, color=comp_colors)
    axes[1, 1].set_title(
        "Сравнение пользователей по общим затраченным калориям",
        fontweight="bold",
    )
    axes[1, 1].set_xlabel("Пользователи")
    axes[1, 1].set_ylabel("Общие калории")
    axes[1, 1].tick_params(axis="x", rotation=35)
    axes[1, 1].set_ylim(0, max(comp_cals) * 1.15 if comp_cals else 1000)
    axes[1, 1].bar_label(bars_comp, padding=2, fontsize=9)

    legend_patches = [
        mpatches.Patch(color="#ff4d4d", label="Продвинутый"),
        mpatches.Patch(color="#ffb84d", label="Средний"),
        mpatches.Patch(color="#5cd65c", label="Начальный"),
    ]
    axes[1, 1].legend(handles=legend_patches, title="Уровень подготовки")

    plt.tight_layout(h_pad=2.0, w_pad=2.0)
    plt.show()


def main():
    users = load_users_data("users.xml")
    workouts = load_workouts_data("workouts.xml")

    if not users or not workouts:
        print("Не удалось загрузить данные для анализа.")
        return
    
    attach_workouts_to_users(users, workouts)

    get_stats(users, workouts)
    analyze_user_activity(users)
    analyze_workout_types(workouts)

    target_name = "Борис"
    user_obj = next((u for u in users if u["name"].lower() == target_name.lower()), None)
    user_workouts = find_user_workouts(users, target_name)
    analyze_user(user_obj, user_workouts)

    visualize_data(users, workouts)


if __name__ == "__main__":
    main()