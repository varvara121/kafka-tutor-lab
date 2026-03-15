import json


def validate(message):
    """Проверяет корректность сообщения о занятии на репетиторской платформе"""

    try:
        data = json.loads(message)

        # Обязательные поля
        required_fields = [
            "event_type",
            "tutor",
            "student",
            "subject",
            "lesson_type",
            "lesson_datetime",
            "duration_minutes",
            "price",
            "rating",
            "payment_status"
        ]

        # Проверка наличия всех полей
        for field in required_fields:
            if field not in data:
                print(f"❌ Missing field: {field}")
                return False

        # Проверка типа события
        if data["event_type"] != "lesson_completed":
            print(f"❌ Invalid event_type: {data['event_type']}")
            return False

        # Проверка цены
        if data["price"] <= 0:
            print(f"❌ Invalid price: {data['price']}")
            return False
        if data["price"] > 10000:
            print(f"❌ Price too high: {data['price']}")
            return False

        # Проверка длительности
        valid_durations = [45, 60, 90]
        if data["duration_minutes"] not in valid_durations:
            print(f"❌ Invalid duration: {data['duration_minutes']}")
            return False

        # Проверка рейтинга
        if data["rating"] < 1.0 or data["rating"] > 5.0:
            print(f"❌ Invalid rating: {data['rating']}")
            return False

        # Проверка статуса оплаты
        valid_payment_statuses = ["paid", "pending"]
        if data["payment_status"] not in valid_payment_statuses:
            print(f"❌ Invalid payment_status: {data['payment_status']}")
            return False

        # Проверка, что имена не пустые
        if not data["tutor"] or not data["student"] or not data["subject"]:
            print("❌ Empty tutor/student/subject")
            return False

        # Проверка, что если есть отзыв, он не слишком длинный
        if "review" in data and len(data["review"]) > 500:
            print("❌ Review too long")
            return False

        return True

    except json.JSONDecodeError:
        print("❌ Invalid JSON")
        return False
    except Exception as e:
        print(f"❌ Validation error: {e}")
        return False