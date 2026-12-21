from collections import defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

from load_data import load_records


def mean_column(records: list[dict], field: str) -> float:
    if not records:
        return 0.0
    return sum(r[field] for r in records) / len(records)


def group_mean(records: list[dict], group_field: str, value_field: str) -> dict[str, float]:
    sums: dict[str, float] = defaultdict(float)
    counts: dict[str, int] = defaultdict(int)
    for r in records:
        key = r[group_field]
        if key:
            sums[key] += r[value_field]
            counts[key] += 1
    return {k: sums[k] / counts[k] for k in sums}


def top_group(means: dict[str, float]) -> tuple[str, float]:
    if not means:
        return ("нет данных", 0.0)
    return max(means.items(), key=lambda item: item[1])


def compare_two_groups(means: dict[str, float], group_a: str, group_b: str) -> str:
    val_a = means.get(group_a, 0.0)
    val_b = means.get(group_b, 0.0)
    diff = val_a - val_b
    return f"{group_a}: {val_a:.2f} vs {group_b}: {val_b:.2f} (разница: {diff:+.2f})"


def run_numpy_block(records: list[dict]) -> dict:
    values = np.array([r["happiness"] for r in records], dtype=float)
    mean_val = float(values.mean())
    max_val = float(values.max())
    above_average = values[values > mean_val]

    table = np.array(
        [[r["sleep"], r["happiness"]] for r in records],
        dtype=float,
    )

    print("NumPy values.shape:", values.shape)
    print(f"NumPy mean / max: {mean_val:.2f} / {max_val:.2f}")
    print("NumPy above_average count:", len(above_average))
    print("NumPy table.shape:", table.shape)
    print("NumPy table[:3, :2]:\n", table[:3, :2])

    return {
        "values": values,
        "table": table,
        "mean": mean_val,
        "max": max_val,
        "above_avg_count": len(above_average),
    }


def make_charts(
    records: list[dict],
    by_age: dict[str, float],
    by_country: dict[str, float],
    out_dir: Path,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    order = ["18-24", "25-34", "35-44", "45-54", "55+"]
    ages = [g for g in order if g in by_age]
    age_vals = [by_age[g] for g in ages]
    fig, ax = plt.subplots()
    ax.plot(ages, age_vals, marker="o")
    ax.set_title("Средний уровень счастья по возрастным группам")
    ax.set_xlabel("Возрастная группа")
    ax.set_ylabel("Happiness Score")
    fig.savefig(out_dir / "by_age_group.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    countries = sorted(by_country.keys(), key=lambda k: by_country[k], reverse=True)
    country_vals = [by_country[c] for c in countries]
    fig, ax = plt.subplots()
    ax.bar(countries, country_vals)
    ax.set_ylim(bottom=0)
    ax.set_title("Средний уровень счастья по странам")
    ax.set_xlabel("Страна")
    ax.set_ylabel("Happiness Score")
    ax.tick_params(axis="x", rotation=30)
    fig.savefig(out_dir / "by_country.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    happiness = [r["happiness"] for r in records]
    fig, ax = plt.subplots()
    ax.hist(happiness, bins=20)
    ax.set_title("Распределение уровня счастья")
    ax.set_xlabel("Happiness Score")
    ax.set_ylabel("Количество человек")
    fig.savefig(out_dir / "hist_happiness.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    sleeps = [r["sleep"] for r in records]
    fig, ax = plt.subplots()
    ax.scatter(sleeps, happiness, alpha=0.4)
    ax.set_title("Зависимость уровня счастья от часов сна")
    ax.set_xlabel("Sleep Hours")
    ax.set_ylabel("Happiness Score")
    fig.savefig(out_dir / "scatter_sleep_happiness.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    records = load_records(root / "data" / "source.csv")

    mean_happiness = mean_column(records, "happiness")
    mean_ratio = mean_column(records, "sleep_screen_ratio")

    by_country = group_mean(records, "country", "happiness")
    by_age = group_mean(records, "age_group", "happiness")
    by_gender = group_mean(records, "gender", "happiness")

    best_country, best_country_val = top_group(by_country)
    best_age, best_age_val = top_group(by_age)
    comparison = compare_two_groups(by_gender, "Female", "Male")

    np_stats = run_numpy_block(records)
    make_charts(records, by_age, by_country, root / "charts")

    lines = [
        f"Строк в файле: {len(records)}",
        f"Средний уровень счастья: {mean_happiness:.2f}",
        f"Средний индекс сон/экран: {mean_ratio:.2f}",
        f"Страна с самым высоким средним счастьем: {best_country} ({best_country_val:.2f})",
        f"Максимум по возрастным группам: {best_age} ({best_age_val:.2f})",
        f"Сравнение двух групп (Female vs Male): {comparison}",
        f"NumPy значений выше среднего: {np_stats['above_avg_count']} из {np_stats['values'].size}",
        f"NumPy форма таблицы (сон, счастье): {np_stats['table'].shape}",
    ]

    output_text = "\n".join(lines) + "\n"
    print("\n--- ИТОГИ ---")
    print(output_text)

    results_dir = root / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    (results_dir / "answers.txt").write_text(output_text, encoding="utf-8")


if __name__ == "__main__":
    main()