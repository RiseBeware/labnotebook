# === Stage 2: Проверка полей ===
# Project: LabNotebook
import datetime


class ExperimentInputError(ValueError):
    """Ошибка при вводе полей опыта."""


def normalize_text(value):
    if value is None:
        raise ExperimentInputError("Поле не может быть пустым.")
    text = str(value).strip()
    if not text:
        raise ExperimentInputError("Поле не может быть пустым.")
    return text


def normalize_title(value):
    text = normalize_text(value)
    if len(text) < 1 or len(text) > 100:
        raise ExperimentInputError("Название должно содержать от 1 до 100 символов.")
    return text


def normalize_sample(value):
    text = normalize_text(value)
    if len(text) < 1 or len(text) > 200:
        raise ExperimentInputError("Образец должен содержать от 1 до 200 символов.")
    return text


def normalize_date(value):
    if value is None:
        raise ExperimentInputError("Дата не может быть пустой.")
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    text = str(value).strip()
    if not text:
        raise ExperimentInputError("Дата не может быть пустой.")
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d.%m.%y", "%Y/%m/%d"):
        try:
            return datetime.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ExperimentInputError("Неверный формат даты. Ожидается формат ДД.ММ.ГГГГ или ГГГГ-ММ-ДД.")


def normalize_responsible(value):
    text = normalize_text(value)
    if len(text) < 1 or len(text) > 120:
        raise ExperimentInputError("Ответственный должен содержать от 1 до 120 символов.")
    return text


def validate_experiment(title, sample, date, responsible):
    try:
        normalized_title = normalize_title(title)
        normalized_sample = normalize_sample(sample)
        normalized_date = normalize_date(date)
        normalized_responsible = normalize_responsible(responsible)
    except ExperimentInputError as exc:
        raise exc
    return {
        "title": normalized_title,
        "sample": normalized_sample,
        "date": normalized_date,
        "responsible": normalized_responsible,
    }
