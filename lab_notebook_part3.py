# === Stage 3: Хранилище в памяти ===
# Project: LabNotebook
memory_store.py

from datetime import date


class Experiment:
    """Сущность «опыт» из лабораторного журнала.

    Поля: название, образец, дата проведения, ответственный.
    """

    def __init__(self, name, sample, performed_on, responsible):
        self.name = name
        self.sample = sample
        self.performed_on = performed_on
        self.responsible = responsible


class ExperimentStore:
    """Хранилище опытов в памяти.

    Поддерживает добавление, получение по идентификатору и список.
    Идентификатор — инкрементное целое число, начинающееся с 1.
    """

    def __init__(self):
        self._experiments = {}
        self._next_id = 1

    def add_experiment(self, name, sample, performed_on, responsible):
        """Добавить опыт и вернуть его идентификатор."""
        experiment = Experiment(name, sample, performed_on, responsible)
        experiment_id = self._next_id
        self._experiments[experiment_id] = experiment
        self._next_id += 1
        return experiment_id

    def get_experiment(self, experiment_id):
        """Вернуть опыт по идентификатору или None, если не найден."""
        return self._experiments.get(experiment_id)

    def list_experiments(self):
        """Вернуть список опытов, отсортированный по идентификатору."""
        return [self._experiments[key] for key in sorted(self._experiments)]


def parse_date(value):
    """Преобразовать строку в объект date.

    Ожидаемый формат: ДД.ММ.ГГГГ. Возвращает None при ошибке.
    """
    try:
        parts = value.strip().split(".")
        if len(parts) != 3:
            return None
        day, month, year = int(parts[0]), int(parts[1]), int(parts[2])
        return date(year, month, day)
    except (ValueError, TypeError):
        return None


if __name__ == "__main__":
    store = ExperimentStore()
    experiment_id = store.add_experiment(
        "Реакция осадления",
        "Раствор сульфата меди",
        "12.03.2024",
        "Иванов А. В.",
    )
    print("Добавлен опыт с идентификатором:", experiment_id)
    experiment = store.get_experiment(experiment_id)
    print("Название:", experiment.name)
    print("Образец:", experiment.sample)
    print("Дата:", experiment.performed_on)
    print("Ответственный:", experiment.responsible)
    print("Список опытов:", store.list_experiments())
