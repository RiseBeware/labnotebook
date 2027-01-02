# === Stage 4: Редактирование записей ===
# Project: LabNotebook
from datetime import date


ALLOWED_EXPERIMENT_FIELDS = ("название", "образец", "дата", "ответственный")


def is_valid_experiment_update(data):
    if not isinstance(data, dict):
        return False
    for key in data:
        if key not in ALLOWED_EXPERIMENT_FIELDS:
            return False
    return True


def normalize_experiment_update(data):
    if not is_valid_experiment_update(data):
        raise ValueError("Допустимы только поля: "
                         + ", ".join(ALLOWED_EXPERIMENT_FIELDS))

    result = {}

    if "название" in data:
        if not isinstance(data["название"], str):
            raise ValueError("Поле «название» должно быть строкой")
        result["название"] = data["название"].strip()

    if "образец" in data:
        if not isinstance(data["образец"], str):
            raise ValueError("Поле «образец» должно быть строкой")
        result["образец"] = data["образец"].strip()

    if "дата" in data:
        value = data["дата"]
        if isinstance(value, date):
            result["дата"] = value
        elif isinstance(value, str):
            try:
                result["дата"] = date.fromisoformat(value.strip())
            except ValueError:
                raise ValueError("Поле «дата» должно быть ISO-датой")
        else:
            raise ValueError("Поле «дата» должно быть строкой или датой")

    if "ответственный" in data:
        value = data["ответственный"]
        if isinstance(value, str):
            result["ответственный"] = value.strip()
        elif isinstance(value, int):
            result["ответственный"] = value
        else:
            raise ValueError("Поле «ответственный» должно быть строкой или числом")

    return result
