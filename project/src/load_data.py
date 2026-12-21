import csv
from pathlib import Path


def get_age_group(age: int) -> str:
    if age <= 24:
        return "18-24"
    if age <= 34:
        return "25-34"
    if age <= 44:
        return "35-44"
    if age <= 54:
        return "45-54"
    return "55+"


def load_records(csv_path: str | Path) -> list[dict]:
    path = Path(csv_path)
    records: list[dict] = []

    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                age = int(row["Age"])
                sleep = float(row["Sleep Hours"])
                work = float(row["Work Hours per Week"])
                screen = float(row["Screen Time per Day (Hours)"])
                social = float(row["Social Interaction Score"])
                happiness = float(row["Happiness Score"])
            except (KeyError, ValueError, TypeError):
                continue

            country = (row.get("Country") or "").strip()
            gender = (row.get("Gender") or "").strip()
            condition = (row.get("Mental Health Condition") or "").strip()
            stress = (row.get("Stress Level") or "").strip()
            exercise = (row.get("Exercise Level") or "").strip()
            diet = (row.get("Diet Type") or "").strip()

            sleep_screen_ratio = sleep / screen if screen > 0 else 0.0

            records.append(
                {
                    "country": country,
                    "age": age,
                    "age_group": get_age_group(age),
                    "gender": gender,
                    "exercise": exercise,
                    "diet": diet,
                    "sleep": sleep,
                    "stress": stress,
                    "condition": condition,
                    "work": work,
                    "screen": screen,
                    "social": social,
                    "happiness": happiness,
                    "sleep_screen_ratio": sleep_screen_ratio,
                }
            )

    return records