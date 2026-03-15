import json
import random
from datetime import datetime, timedelta

# Данные для генерации
tutors = [
    "Александр Петров (математика)", "Елена Смирнова (русский язык)",
    "Дмитрий Иванов (физика)", "Ольга Козлова (английский язык)",
    "Михаил Сидоров (химия)", "Анна Морозова (история)",
    "Сергей Волков (информатика)", "Татьяна Лебедева (биология)",
    "Андрей Павлов (обществознание)", "Наталья Соколова (литература)"
]

students = [
    "Иван Петров (9 класс)", "Мария Иванова (11 класс)", "Павел Смирнов (8 класс)",
    "Екатерина Козлова (10 класс)", "Дмитрий Морозов (7 класс)",
    "Анна Волкова (5 класс)", "Максим Лебедев (11 класс)", "Юлия Соколова (9 класс)",
    "Артем Зайцев (6 класс)", "Полина Новикова (8 класс)", "Кирилл Васильев (10 класс)"
]

subjects = [
    "Математика", "Русский язык", "Физика", "Английский язык", "Химия",
    "История", "Информатика", "Биология", "Обществознание", "Литература"
]

lesson_types = ["Первое занятие", "Обычное занятие", "Подготовка к ЕГЭ", "Подготовка к ОГЭ", "Повторение"]


def generate_message():
    """Генерирует случайное событие занятия на репетиторской платформе"""

    # Случайные данные
    tutor = random.choice(tutors)
    student = random.choice(students)
    subject = random.choice(subjects)
    lesson_type = random.choice(lesson_types)

    # Генерация даты занятия (от 30 дней назад до 30 дней вперед)
    lesson_date = datetime.now() + timedelta(days=random.randint(-30, 30))
    lesson_datetime = lesson_date.strftime("%Y-%m-%d %H:%M:%S")

    # Длительность занятия (45, 60 или 90 минут)
    duration = random.choice([45, 60, 90])

    # Стоимость занятия (от 500 до 3000 рублей)
    if "ЕГЭ" in lesson_type or "ОГЭ" in lesson_type:
        price = random.randint(1500, 3000)
    elif subject in ["Математика", "Физика", "Английский язык"]:
        price = random.randint(1000, 2500)
    else:
        price = random.randint(500, 1500)

    # Рейтинг занятия (от 1 до 5)
    rating = round(random.uniform(3.0, 5.0), 1)

    # Отзыв (случайный текст)
    reviews = [
        "Отличное занятие! Всё понятно объяснил",
        "Хороший преподаватель, но немного торопится",
        "Замечательный урок, будем заниматься дальше",
        "Нормально, но могло быть лучше",
        "Превосходно! Ребенок в восторге",
        "Спасибо за занятие, очень помогли",
        "Интересно и познавательно"
    ]
    review = random.choice(reviews) if random.random() > 0.3 else ""  # 70% занятий с отзывом

    data = {
        "event_type": "lesson_completed",
        "tutor": tutor,
        "student": student,
        "subject": subject,
        "lesson_type": lesson_type,
        "lesson_datetime": lesson_datetime,
        "duration_minutes": duration,
        "price": price,
        "rating": rating,
        "review": review,
        "payment_status": random.choice(["paid", "pending", "paid", "paid"]),  # 75% оплачено
        "timestamp": datetime.utcnow().isoformat()
    }

    return json.dumps(data, ensure_ascii=False)