def get_nested(data, *keys, default="не указан"):
    """Безопасно получает значение из вложенных словарей."""
    current = data
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return default if current is None else current


class Course:
    def __init__(self, course_info):
        self.title = course_info.get("title", "без названия")
        self.category = course_info.get("category", "не указана")
        self.active = course_info.get("active", False)
        self.teacher_email = get_nested(
            course_info,
            "teacher",
            "email",
            default="не указан"
        )

    def summary(self):
        status = "активен" if self.active else "неактивен"
        return f"{self.title}; {self.category}; {status}; email {self.teacher_email}"


defaults = {"active": True, "category": "обязательный"}

course_data = {
    "title": "Основы Python",
    "teacher": {"name": "Анна Сергеевна"}
}

# 1. Объединяем defaults и course_data в новый словарь course
course = defaults | course_data

# Добавляем второй курс без ключа teacher
second_course = defaults | {
    "title": "Git для начинающих"
}

# Создаём список объектов Course и перебираем его циклом for
courses = [Course(course), Course(second_course)]

for item in courses:
    print(item.summary())