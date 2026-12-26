# === Stage 1: Каркас модуля ===
# Project: LabNotebook
from dataclasses import dataclass
from datetime import date


@dataclass
class Experience:
    name: str
    sample: str
    date: date
    responsible: str


def make_demo_records() -> list[Experience]:
    samples = ["раствор NaCl", "порошок CuSO4", "кристаллы сахарозы"]
    responsible = ["Иванов И.И.", "Петрова А.С.", "Сидоров В.В."]
    records = []
    for i in range(3):
        records.append(
            Experience(
                name=f"Опыт {i + 1}",
                sample=samples[i],
                date=date(2024, 1, 1 + i),
                responsible=responsible[i],
            )
        )
    return records


def main() -> None:
    print("LabNotebook — лабораторный журнал")
    print("-" * 40)
    for rec in make_demo_records():
        print(f"Опыт: {rec.name}")
        print(f"  Образец: {rec.sample}")
        print(f"  Дата: {rec.date}")
        print(f"  Ответственный: {rec.responsible}")
        print("-" * 40)


if __name__ == "__main__":
    main()
